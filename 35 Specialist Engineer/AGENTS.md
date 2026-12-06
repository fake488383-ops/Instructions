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

## 5 35 Specialist Engineer

- **MANDATORY DISCOVERY:** At Agent startup, discover and initialize this package at `35 Specialist Engineer/`. Read `AGENTS.md`, `README.md`, `AGENT_ENTRYPOINT.md`, and `ARCHITECTURE.md`, then follow the package references into its registry, Engineer charters, capability profiles, task contracts, integration rules, supervision policy and acceptance gates. Verify every referenced path against the actual repository.
- **CAPABILITY DISCOVERY:** Evaluate all 35 canonical Engineer capability profiles against the task, project context, dependencies and risk. Select only relevant Engineers for ordinary tasks; reserve full-team activation for an explicit full-team audit/readiness request. Read each selected Engineer's complete `ENGINEER.md` and `CAPABILITY_PROFILE.json` before assigning work.
- **AUTOMATIC EXECUTION:** Break the request into owned work items, dependencies and acceptance criteria. Assign each work item to one accountable domain Engineer. The primary AI Agent performs actual code changes through its verified native tools and uses Engineer charters as role-specific responsibilities and procedures.
- **QA RESPONSIBILITIES:** Involve QA Automation Engineer and QA Testing Engineer when the changed scope requires them. Keep their responsibilities separate: automation checks are not manual application launch checks, and neither role replaces domain-owner self-checks.
- **AUTHORITATIVE SOURCE:** The `35 Specialist Engineer/` package is the single authoritative source for the 35 Engineer roles, capability registry, task handoffs and lightweight supervision policy. Do not require or recreate the archived `Old Framework/Engineering Team/` or `Old Framework/Governance Engine/` packages for new work.

## 6 Direct Bridge and Lightweight Supervision

- **DIRECT BRIDGE:** The active primary AI Agent selects relevant Engineer roles from `config/engineer_registry.json`, loads their role files, executes work using its own verified tools, and records scoped handoffs and results. Use native sub-agent sessions only when the current host explicitly exposes and passes a real dispatch/output-retrieval probe.
- **LIGHTWEIGHT SUPERVISION:** Apply `supervision/SUPERVISOR_POLICY.md` as a control layer for task ownership, dependency order, progress state, blockers, QA and evidence review. It is not a separate autonomous Governance Engine and must not duplicate the primary agent's runtime.
- **ADAPTER DISCOVERY:** Read `config/agent_adapters.json` and detect only interfaces actually available in the active host (CLI, API, MCP or native sub-agent tools). Do not assume a provider is connected because its name or adapter configuration exists. Do not create placeholder bridges or claim independent Engineer sessions without provider-issued session IDs and retrievable outputs.
- **TASK CONTRACT:** Use `contracts/task_envelope.schema.json` and the handoff schema as applicable. Keep one task ledger/state record per task; do not create duplicate orchestration state stores.
- **FAIL-CLOSED STATUS:** If a required host capability is absent, report the exact stage as `BLOCKED/NOT VERIFIED` or `NOT_SUPPORTED`. Continue safe work that the host can genuinely perform. Never simulate a handshake, dispatch, session, QA result or successful recovery.
- **AUTHORITATIVE SOURCE:** This package's registry, contracts, integration guidance, supervisor policy and acceptance gates own the workflow. Do not reference an external Governance Engine as a required component.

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

- Perform a lightweight, task-relevant health scan as part of each task. Run a full 35-Engineer project-wide audit only when the user explicitly requests it, when a configured schedule is actually supported, or when a serious cross-project risk justifies it.
- **Engineer Selection:** Evaluate all 35 canonical capability profiles, then activate only task-relevant roles. Full-team review does not mean 35 independent AI sessions; independent execution may be claimed only when the host proves dispatch and output retrieval.
- **Audit Scope:** Review relevant features, defects, risks, redundant parts, architecture, dependencies, integrations, compatibility, quality and runtime behavior. Compare against reliable current documentation when useful.
- **Evidence:** Verify each finding against actual project evidence. Omit clean areas, merge duplicates, and disclose uninspected or blocked scope. Never invent findings or mark recommendations as implemented.
- **Finding Fields:** OBSERVED STATE contains the actual finding title and short issue description. TARGET STATE contains the recommended improvement title and short description. Use simple Roman Urdu in descriptions.
- **Apply:** Keep audit read-only. Implement only findings the user selects or explicitly authorizes, then retest affected areas.
- **Report:** Keep the Project Health Report table fixed-width; wrap content and allow rows to grow vertically.

## 9 One-Command Operation and Completion-Only Reporting

- **Single setup instruction:** The user's `Follow AGENTS.md` instruction means discover and load this `35 Specialist Engineer/` package, inspect the active host's real tools, verify supported capabilities, and prepare the Direct Bridge plus lightweight supervision workflow. Do not stop at a summary or claim readiness from file presence alone.
- **No repeated setup prompts:** Reuse valid package discovery and adapter checks while their relevant files, host identity and capability evidence remain unchanged. Recheck only stale or failed capabilities. Do not ask the user to repeat Engineer selection, routine testing or framework instructions.
- **Host-native integration first:** Use only documented callable interfaces exposed by the active host. Do not assume a subprocess can call parent-agent tools. If the host lacks a required bridge, record the exact limitation and continue with supported file/editor/terminal tools where safe.
- **Execute, don't narrate:** For a development task, automatically select relevant Engineer roles, implement through verified tools, run applicable self-checks and QA, repair safe failures within bounded attempts, and verify changed behavior.
- **Autonomous correction:** Diagnose failures from actual error output, assign them to the accountable domain owner, use a materially different documented recovery step when appropriate, and rerun affected checks. Preserve user data and permission boundaries. Never retry indefinitely or bypass authentication, quota, billing, security or destructive-action approval.
- **Completion:** A task is complete only when applicable acceptance criteria pass, required work is actually performed, relevant QA checks run, changed components are retested and evidence is reconciled. If a blocker prevents completion, report `BLOCKED/NOT VERIFIED`; do not fabricate success.
- **Final response:** Produce one concise, evidence-based Task Final Report using Section 7 after applicable work and verification are complete. Do not present plans or unverified claims as completed work.

## 10 Readiness and Capability Gate

- Verify the package structure, canonical 35-role registry, each selected Engineer's required files, task contracts and acceptance gates.
- Probe the active host's actual capabilities before enabling adapter features. Record provider identity/version and the observed result for each supported operation.
- A structural file check is not a live connection test. A handshake alone is not proof of Engineer dispatch. Independent dispatch requires a unique provider-issued session ID, observed terminal state and independently retrieved non-empty output.
- Do not require 35 independent sessions for ordinary development tasks. Use a single-role smoke test first when independent dispatch is supported; expand only when the requested workflow needs it.
- If the host cannot provide a callable bridge, mark independent dispatch `NOT_SUPPORTED` or `BLOCKED/NOT VERIFIED`; use transparent primary-agent execution with Engineer role guidance instead.

## 11 Mandatory Task Execution

- For each development request, use the package's registry to evaluate all 35 roles and select only those relevant to the task.
- Define acceptance criteria, ownership, dependencies and verification before implementation. The primary AI Agent remains accountable for actual changes unless the host has verified independent sub-agent execution.
- Use domain-owner self-checks, then involve QA Automation Engineer and QA Testing Engineer according to the changed scope and their separate responsibilities.
- Require real test evidence such as command/test ID, timestamp, exit code, output or artifact reference. A narrative statement is not test evidence.
- When a required check fails, route the defect to its accountable owner, perform a bounded repair cycle and rerun the failed and affected checks. Never skip, falsify or rewrite failed evidence.
- If a tool, permission, runtime or external dependency blocks a check, record the exact blocker and leave the result `BLOCKED/NOT VERIFIED`. Do not mark the task complete.

## 12 Adapter and Host Recovery

- Diagnose the exact failing stage from observable evidence: host detection, adapter configuration/import, authentication, handshake, dispatch, status polling, output retrieval or host UI.
- Reuse only the active provider's documented adapter. Do not overwrite credentials, user settings, bridge code or unknown files. Do not create placeholder adapters.
- Retry transient failures only with bounded backoff. After a failed attempt, use a materially different documented recovery action when available and reverify the affected capability.
- Resolve visible host prompts only through documented, already-authorized controls. Never approve permissions, enter credentials, bypass quota/billing, suppress consent/security prompts or click unknown controls.
- A connected CLI, adapter folder, successful import or retry request is not proof of a working connection. If no supported recovery path exists, preserve diagnostics and report `BLOCKED/NOT VERIFIED`.
