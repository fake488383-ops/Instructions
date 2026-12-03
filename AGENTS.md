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

- Follow the complete Engineering Discipline Framework maintained in the project-root `Engineering Team/` directory. This root-level framework is the authoritative source for the 35 Engineers, their specialist roles, responsibilities, capabilities, collaboration, governance, and engineering procedures. Read and follow all applicable framework instructions before assigning or performing engineering work.

## 5 Governance Engine

- Follow the complete Governance Engineering framework maintained in the project-root `Governance Engine/` directory. Its responsibility is to verify that the AI Agent correctly understands user requirements, activates and follows the Engineer Framework, connects and coordinates the required Engineers, follows the defined workflow, and keeps execution aligned with the user's requirements. It automates operational monitoring, diagnosis, safe recovery, and evidence recording. It does **not** test product features or replace QA Engineers.


## 6 Mandatory Framework Activation and Coordination

When the user says **"Follow AGENTS.md"**, or this reusable framework is first introduced into a project or the active coding-agent host changes, the AI Agent must activate and coordinate both framework packages before ordinary development.

- Read this file and load the applicable authoritative instructions from the two framework packages: `Engineering Team/` and `Governance Engine/`.
- Follow the ownership boundary strictly:
  - **Engineer responsibilities, specialist role definitions, domain decisions, engineering procedures, and Engineer capability/profile requirements** must be governed by `Engineering Team/`.
  - **Governance Engine requirement-understanding checks, Engineer Framework activation/compliance, AI Agent-to-Engineer connectivity, task assignment and handoff verification, workflow monitoring, operational diagnosis/recovery, and evidence of Agent/framework correctness** must be governed by `Governance Engine/`. It does not perform product-feature testing.
  - **AI Agent decision-making, decision authority, autonomy boundaries, task prioritization, cross-framework coordination, conflict resolution, risk-based escalation, exceptions, and governance accountability** must be governed by `Governance Engine/`.
  - The AI Agent coordinates both packages, assigns work to the correct owner, supplies required project context, follows their instructions, and verifies that their responsibilities are fulfilled. It must not move one component's operational rules into another component.
- Apply Governance proportionately: load its relevant policies for material decisions, cross-domain conflicts, authority or permission uncertainty, consequential changes, and risk-sensitive work. Do not add needless ceremony to routine, low-risk, reversible tasks.
- **Governance and Operational Verification:** Read `Governance Engine/ENGINEERING_CONTRACT.md`, `Governance Engine/Engine/engine_config.json`, and all applicable policies before consequential decisions. Use the existing Governance Engine components for the checks they actually implement. Do not assume a separate `governance_engine.py` exists or claim policy automation ran unless a real executable component and its output are verified.
- Let the Governance Engine perform its documented first-use bootstrap and runtime-integration procedure. Let the Engineers framework define and govern the canonical 35 specialist roles. Let Governance control the AI Agent's decision process without replacing either package's procedures or ownership.
- For each task, select the relevant Engineers according to their framework, and use the Governance Engine to verify that the AI Agent and Engineer Framework are correctly connected, activated, coordinated, and following the user's requirements. QA Testing Engineer and QA Automation Engineer independently own product-feature testing within their specialist QA responsibilities; the Governance Engine does not perform or supervise that feature testing.
- Make autonomous decisions and perform authorized, safe, reversible work without repeatedly asking the user for routine approval. Follow the Governance authority and autonomy policy for destructive, privileged, sensitive, external, deployment, financial, or irreversible actions; obtain applicable explicit authorization and never bypass security or provider controls.
- Follow the active host's real supported capabilities and permissions. If a required runtime capability is unavailable, unsupported, or permission-blocked, report the exact limitation honestly. Never fabricate dispatch, session activity, test results, approvals, or readiness.

**Ownership and non-duplication:** Each component's detailed instructions belong in its own package. Keep `AGENTS.md` as the central entry point and framework-coordination contract only. Preserve the portable framework root as exactly `AGENTS.md`, `Engineering Team/`, and `Governance Engine/`; do not add unrelated root-level files or folders.

## 6.1 Autonomous First-Use Setup — Agent-Owned, Not User-Operated

When this framework is introduced, the user says "Follow AGENTS.md", or the active host/runtime changes, the AI Agent itself owns the complete setup and verification workflow. Do not tell the user to open PowerShell/Terminal, run commands, edit configuration, install adapters, connect tools, copy files, or perform routine setup manually.

- Automatically inspect the current workspace, operating system, available executables, active coding-agent host, exposed agent/subagent tools, provider integrations, permissions, and existing adapter/configuration files using capabilities already available to the Agent.
- Reuse and validate existing components first. Never create a second adapter, orchestrator, registry, scheduler, lock manager, or configuration when a suitable implementation already exists.
- Inspect the actual implementation boundary before assuming orchestration exists. The current `Governance Engine/Engine/engine.py` is a run-record coordinator unless source inspection proves it can dispatch sessions. If real dispatch orchestration is missing, extend the existing `Governance Engine/Engine/` and `Governance Engine/Agent/` components to provide adapter loading, Engineer work-packet creation, real session dispatch, status/output collection, bounded concurrency/timeouts/cancellation where supported, scope controls, and evidence recording. Do not create a parallel orchestrator or treat a protocol/example manifest as an implementation.
- Keep every provider adapter, adapter manifest, generated provider-specific JSON, test evidence, and operational log inside `Governance Engine/`. Do not create OpenCode/Claude/Antigravity folders, JSON files, or other provider configuration at the project root. Use provider-native settings only where already supported and authorized; if a provider requires a root-level file, do not create it and report the exact constraint.
- Execute applicable bootstrap, registry, test, and diagnostic scripts yourself through the active host's authorized terminal/tool interface. Do not merely print commands for the user.
- If an adapter or integration component is missing, inspect the installed provider's actual version and supported interfaces, then implement the provider-specific adapter in the existing `Governance Engine/Adapters/<provider-id>/` location and connect it to the existing coordinator/contract. Do not guess APIs, invent capabilities, or create a parallel execution architecture.
- Automatically configure only supported, authorized, reversible local settings. Preserve existing user configuration and permissions. Do not install software, request elevated privileges, expose secrets, or make destructive/external changes without the authorization required by the Governance policies.
- Run real, harmless integration checks; collect actual session IDs, status, outputs, and sanitized evidence; update capability manifests from observed results only.
- Continue through diagnosis, safe repair, and re-verification without asking the user to repeat known requirements or manually perform steps the Agent can perform itself.
- Ask the user only when a genuine decision, unavailable permission, required credential, destructive action, or external authorization cannot be resolved from existing project instructions and host capabilities. State the precise blocker and the minimum required user action.
- If the active host does not expose a required capability, do not pretend that a local adapter can manufacture it. Report the exact host limitation and the closest supported operating mode; keep independent dispatch marked BLOCKED/NOT VERIFIED.
- Do not declare setup complete merely because scripts ran or files exist. Declare framework validation, provider connection, independent dispatch, and end-to-end multi-agent readiness as separate evidence-backed states. Independent dispatch is verified only after at least two distinct real runtime sessions return their own retrievable outputs. Declare multi-agent readiness only after the adapter and coordinator both pass real integration checks under the active host; otherwise report the exact remaining work or capability blocker.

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
