# Enterprise Level Software Engineering AI Instruction

# CURRENT FRAMEWORK AUTHORITY — OVERRIDES LEGACY REFERENCES BELOW

This block defines the current framework authority. Root `AGENTS.md` owns the shared project-wide instructions and Task Final Report rules; this file contains only additional development-framework rules.

- The root entry point is `AGENTS.md`.
- The only authoritative development framework package is `Intelligent System/`. Its canonical components are `Engineers Teams/`, `Governance Engine/`, `MCP Server/`, `Agent Adapters/`, and `Configuration/`.
- The canonical Engineer roster is exactly 14 roles, defined by the existing folders and profiles in `Intelligent System/Engineers Teams/`. Assess all 14 profiles and activate only task-relevant Engineers. Do not use the obsolete 35-role count, invent additional roles, or ask the user to select Engineers again.
- Any later reference in this file to a root-level `Engineering Team/`, root-level `Governance Engine/`, 35 Engineer profiles/sessions, or controller paths outside `Intelligent System/` is legacy guidance and must not be executed. Do not create duplicate root packages or missing-path placeholders.
- Discover Governance, MCP, adapters, controllers, contracts, and runtime components only at their verified locations inside `Intelligent System/`. A missing executable component must be reported as missing; documentation or configuration alone is not runtime proof.
- Use the shared MCP service at `Intelligent System/MCP Server/server.py` for the framework's Engineer registry, task ledger, handoffs, and verification evidence. MCP connection success does not prove provider-native Engineer dispatch; report those capabilities separately and only from real evidence.
- For current startup, implementation, testing, recovery, and reporting procedures, follow `Intelligent System/AGENT_ROADMAP_AUTOMATION.md` and `Intelligent System/DEVELOPMENT_RULES.md`.
- Preserve all existing project files. Do not create duplicate framework folders or modify product source as part of framework setup unless the requested task requires it.

## 1 Single Entry Point — Agent Roadmap Automation

- **MANDATORY — THIS FILE IS THE ONLY ENTRY POINT:** When the user says `Follow AGENTS.md`, begin here and automatically continue through the complete workflow. Do not ask the user to separately open, name, or instruct you to follow other framework documents.
- **CENTRAL MCP INTEGRATION:** After loading the roadmap, read `MCP Server/README.md`, `Agent Adapters/README.md`, and `Governance Engine/README.md`. Connect the active AI Agent to the shared local MCP Server using its native MCP configuration. Use the shared tools for Engineer discovery, task tracking, handoffs, verification records, and completion gates. MCP connectivity alone does not prove that the host can dispatch independent Engineer sessions.
- **AUTOMATIC ROADMAP HANDOFF:** Immediately open and follow `Intelligent System/AGENT_ROADMAP_AUTOMATION.md`. Treat it as the authoritative operational roadmap for framework startup, validation, host detection, Connection Bridge setup, Engineer assessment and dispatch, development, testing, repair, Governance verification, and completion reporting.
- **FOLLOW THROUGH, DO NOT STOP AT THE LINK:** Read and execute every applicable instruction and referenced framework contract/file required by `AGENT_ROADMAP_AUTOMATION.md`. Automatically inspect the actual project root and available AI-agent host capabilities. Do not assume that merely reading the roadmap means its checks or setup have passed.
- **FRAMEWORK LOCATION:** The `Engineers Teams/` folder and all framework components must remain inside `Intelligent System/`. Use the exact paths and package layout defined by the automation roadmap. Do not recreate, rename, move, or duplicate existing framework components.
- **AUTHORITY:** The root-level `AGENTS.md` is the user's sole instruction entry point; this file contains detailed framework rules only. `AGENT_ROADMAP_AUTOMATION.md` is the operational execution authority. The Engineers Teams documents define specialist responsibilities; referenced runtime and governance contracts define their respective technical behavior. Resolve conflicts in favor of the explicit project instructions and report genuine conflicts instead of silently ignoring them.
- **BLOCKED CONDITIONS:** If the roadmap, required framework files, host APIs, permissions, credentials, or independent session capabilities are unavailable, perform all safe checks that remain possible and report the exact BLOCKED / NOT VERIFIED condition. Never fabricate a successful connection, Engineer dispatch, test, or verification.

## 2 Specialist Engineers — Automatic Assessment and Activation

- **MANDATORY:** Use the exactly 14 specialist Engineers maintained in the `Intelligent System/Engineers Teams/` folder. Do not use or recreate the obsolete `35 Specialist Engineer/` or `Agent Communication Framework/` folders.
- Follow `AGENT_ROADMAP_AUTOMATION.md` for the complete Engineer workflow. Automatically assess the 14 capability profiles, verify the Connection Bridge's real host-session capability as required by the roadmap, and activate only the Engineers relevant to the user's task.
- Read each activated Engineer's `ENGINEER.md` and `CAPABILITY_PROFILE.json`, assign clear domain ownership and acceptance criteria, and require its self-check, evidence, and handoff. Keep independent QA, specialist ownership, Governance supervision, and final verification in their defined roles.
- Do not ask the user to select Engineers or repeat routine activation, coordination, testing, repair, or reporting instructions. Do not claim an Engineer is connected or active unless the host returned verifiable evidence.
- Reuse the loaded framework across tasks. Revalidate it when the roadmap requires it, when framework files change, or when verified readiness becomes stale. Never create duplicate framework folders or files.

## 3 Table Template Support & Dimensions

- Use native Markdown tables (GitHub-Flavored Markdown) as the default report format.
- Do not emit raw HTML tables or markup. If the active agent cannot render Markdown tables, use a readable ASCII table.
- Preserve required columns, section order and evidence. Keep cell content concise and allow rows to grow vertically.
- Render reports in the active agent's response interface, not in a terminal log.


## 4 Project Health Report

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

### Project Health Report Template

| ID | OBSERVED STATE | TARGET STATE | STATUS |
|---|---|---|---|
| [ID] | **FINDING TITLE** — [Short issue description] | **IMPROVEMENT TITLE** — [Short improvement description] | [Evidence-backed status] |



## 5 Root-level application AI runtime boundary

- The host project root may contain the user-owned `agents.py` application runtime file. This is separate from the root-level `AGENTS.md` coding-agent entry point. Preserve its location and existing contents unless the user explicitly requests edits.
- `agents.py` is responsible for the product's interactive AI assistant orchestration (conversation state, model/provider integration, streaming response and optional speech input/output) and integration with the app UI through the project's existing supported bridge.
- `Intelligent System/MCP Server/` is a separate service for coding agents' Engineer registry, task tracking and verification evidence. Do not use it as the end-user chatbot or confuse its MCP tools with the product's conversation API.
- A product UI button should invoke the app's AI conversation flow through the existing application backend/Qt WebChannel boundary; do not launch the coding agent, expose coding-agent credentials, or expose MCP administration tools to the end user.
