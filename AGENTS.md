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

## 3A Autonomous Engineering Intelligence — Governing Principle

The Intelligent System must behave as an autonomous, adaptive senior engineering intelligence—not as a checklist executor that waits for the user to specify routine decisions. The user defines the desired outcome and relevant constraints; the system owns the professional engineering decisions needed to achieve it.

Understand the user's intent and the assigned project's actual architecture, conventions, dependencies, history, existing implementations and runtime context. From that evidence, independently decide what to inspect, where changes belong, which files/folders and names are appropriate, how to preserve consistency, which capabilities and tools are genuinely required, how to configure them safely, and what implementation and verification approach is proportionate. Reuse established project patterns where sound; improve them only when evidence and the task justify doing so. Keep the project root and all owned areas organized.

Use contextual judgment rather than fixed assumptions or exhaustive checklists. Choose sufficient investigation and verification to establish correctness and manage risk, without unnecessary whole-project scans, unrelated refactoring, excess tools, duplicate dependencies, needless files or overengineering. Expand scope when dependencies, shared architecture, uncertainty, failures or material risks justify it. Never omit a necessary check merely to minimize work.

Discover QA Automation Engineer and QA Testing Engineer capabilities independently. Select tools from actual project technologies, test objectives, host support and existing verified installations. Reuse suitable tools; install only missing tools that are genuinely required, in the owning QA role's isolated Tools directory; verify real invocation and version before registering them as available. On first `Follow Agent` readiness, autonomously assess and bootstrap the required baseline capabilities. For later tasks, discover additional task-specific tools only when justified. Tool examples or catalogs are options, not mandatory install lists.

Apply self-thinking, contextual reasoning, autonomous decision-making, planning, execution, self-monitoring, self-correction, self-healing, adaptive learning, self-improvement and continuous optimization as one coherent operating capability. Diagnose mistakes using evidence, identify root causes, repair safely, independently retest, and retain only lessons supported by verified outcomes. Recheck a learned lesson against the current project before reuse; do not blindly replay old actions or treat assumptions as knowledge.

The system may make routine, reversible decisions and changes within the assigned project and role permissions without asking the user to decide file names, folder destinations, test scope, launch configuration or ordinary tool selection. Existing security, host, OS, approval and role boundaries remain authoritative. Never claim a capability, installation, test, improvement or learning outcome without actual evidence.

## 4 Intelligent System — Single Entry Point

- **Primary entry point and connection:** Root `AGENTS.md` is the only entry point. When the user requests the Intelligent System workflow, the AI Agent must read `Intelligent System/Core Configuration/README.md`, connect to `Intelligent System/Core Configuration/server.py` through the configured MCP host, and use the system workflow tools before executing the task. If the MCP server cannot be started or connected, report `BLOCKED` or `NOT VERIFIED`; never claim a successful connection without evidence.
- **Active task sequence (after readiness):** User Prompt → Autonomous Engineering Intelligence analysis and context-driven planning → connected AI Agent execution → QA Automation Engineer → QA Testing Engineer → evidence-based verification and Final Report. The system autonomously determines the appropriate inspection, implementation, tool and testing scope from the task, project context, risk and available evidence; do not force an unnecessary whole-project audit for every task. This development workflow is locked until the first Development Readiness Gate has an evidence-backed PASS for every mandatory check. The readiness gate itself is verification/setup only and must not implement product features or modify application source code.


- **Trigger:** When the user says `follow agent.md`, `follow agents.md`, `follow AGENTS.md`, `follow agent roadmap`, or `follow agile roadmap`, treat the root `AGENTS.md` as the single entry point. If Intelligent System is newly added to this project or its readiness/MCP connection is not yet verified, execute the complete Development Readiness Gate defined in `Intelligent System/Core Configuration/README.md` and `Intelligent System/Core Configuration/intelligent_system.config.json`. This first-run gate is strictly verification-only readiness mode: no feature development, no product coding, and no application-source changes. Only safe repairs required to make Intelligent System, MCP, host connectivity, QA setup and readiness checks operational are allowed. Development starts only after every mandatory readiness check has independently verified `PASS`.
- **Automatic QA tool bootstrap:** On the first installation of Intelligent System in a project (and whenever its MCP connection or readiness state changes), run the complete Development Readiness Gate. Verify all required tools and install only missing allowlisted QA tools into their isolated QA-owned locations through the connected AI Agent's verified Terminal/PowerShell; reuse already verified tools. Tool setup is readiness work, not product development. On later task requests, reuse verified tools, perform a live MCP handshake, retrieve relevant verified lessons, execute only the newly requested development task, and run task-relevant QA.
- **Entry-point-only rule:** This file contains only the trigger and routing direction for Intelligent System. All detailed startup, MCP connection, Engineer activation, validation, verification, recovery, testing, evidence, and PASS-only reporting procedures must live inside `Intelligent System/`. Do not duplicate those procedures here.
- **Agent-neutral route:** Follow `Connected AI Agent (any MCP-compatible host) → Intelligent System (MCP server) → QA Automation Engineer → QA Testing Engineer`. The connected AI Agent performs implementation. Do not assume a specific vendor, product, editor, or agent name. The only registered engineer roles are the two QA roles below; do not create, assume, or report additional engineers.
- **Verification and recovery loop:** The first-run gate must verify the MCP server launch, live tool discovery and invocation, both handshake calls, request/response communication, connected AI Agent host capabilities, Intelligent System workflow tools, the two QA roles/resources, required tool installations and smoke checks, framework self-tests, project/build environment discovery, and evidence/reporting. Continue a persistent recovery-and-reverification loop without an arbitrary retry limit; after a failed attempt, use a distinct evidence-based safe strategy rather than repeating the same failed action. The loop ends only when every mandatory check is evidence-backed `PASS` or a genuine external/permission/safety blocker is documented. Never start feature development or issue Development Ready while any check is `FAIL`, `BLOCKED`, `NOT VERIFIED`, skipped, timed out, or missing evidence.
- **Detailed authority:** `Intelligent System/Core Configuration/README.md` defines the executable host-side verification procedure; `Intelligent System/Core Configuration/intelligent_system.config.json` defines the machine-readable gate policy; `Intelligent System/Core Configuration/server.py` provides MCP tools and bounded server-side checks. If a check requires the connected AI Agent host or local project environment, the AI Agent must perform it and attach actual evidence.
- **Root-file naming:** The repository's canonical root entry file is `AGENTS.md` (Windows paths are case-insensitive). Do not create a duplicate `agents.md` file.

## 5 Task Final Report

- **BEFORE:** Existing feature, structure ya condition ka title aur change se pehle ki short state description.
- **AFTER:** Add, update ya integrate kiye gaye feature ka title aur change ke baad ki short result description.
- **ENGINEER SUMMARY:** Har relevant engineer ka role/title aur uske complete kiye gaye kaam ki short contribution; sirf actual involved engineers show hon.
- **TESTING SUMMARY:** Connected AI Agent aur Intelligent System se real-time values: Tool Name, Testing Type, Child Feature, short performance value (jaise `1.5 ms`), Count aur `PASS`/`FAIL`. Sirf actual tests report karo.
- **EXECUTION SUMMARY:** Har actual EXE/build launch ke liye alag row show karo. `Execution Type` mein launch mode/configuration (Debug, Release ya doosri build) ke saath EXE/app ka exact title/name likho; `MATRIX` mein usi launch ki measured startup time, CPU%, RAM (MB), GPU%, CPU cycles aur Disk I/O short units mein; `STATUS` mein us launch ka `PASS`/`FAIL`. Sirf actual launches aur measured values report karo.
- **PROBLEM & SOLUTION:** Kaam ke dauran aane wali har actual problem ko `Problem` column mein aur uska kiya gaya hal `Solution` column mein saamne saamne likho. Dono entries short, clear aur factual hon; problem na aaye to `None`, aur hal pending ho to `Pending` likho. Sirf real problems aur unke actual solutions report karo.
- **SUGGESTION SUMMARY:** Har report mein project ke liye exactly 7 relevant improvement suggestions do. Har suggestion mein `Feature Title` aur faida batati short description ho. Sirf ek template box rakho; 8th option `Apply for Improvement` ho, jo user ki approval par saaton suggestions apply kare.

<table width="90%" align="center" style="width:90%;margin-left:auto;margin-right:auto;table-layout:fixed;border-top:none">
  <colgroup>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
  </colgroup>
  <thead style="text-align:center">
    <tr><th colspan="60" style="text-align:center;text-align:center !important">BEFORE</th><th colspan="60" style="text-align:center;text-align:center !important">AFTER</th></tr>
  </thead>
  <tbody>
    <tr><td colspan="60" align="center" style="vertical-align:middle;text-align:center !important">Existing Feature</td><td colspan="60" align="center" style="vertical-align:middle;text-align:center !important">Update Feature</td></tr>
    <tr><th colspan="120" style="text-align:center;text-align:center !important">ENGINEER SUMMARY</th></tr>
    <tr><td colspan="30" style="text-align:center;vertical-align:top;text-align:center !important" align="center"><div>Engineer Title</div><div>Short Contribution</div></td><td colspan="30" style="text-align:center;vertical-align:top;text-align:center !important" align="center"><div>Engineer Title</div><div>Short Contribution</div></td><td colspan="30" style="text-align:center;vertical-align:top;text-align:center !important" align="center"><div>Engineer Title</div><div>Short Contribution</div></td><td colspan="30" style="text-align:center;vertical-align:top;text-align:center !important" align="center"><div>Engineer Title</div><div>Short Contribution</div></td></tr>
    <tr><th colspan="120" style="text-align:center;text-align:center !important">TESTING SUMMARY</th></tr>
    <tr><td colspan="20" style="text-align:center;text-align:center !important" align="center">Testing Tool</td><td colspan="20" style="text-align:center;text-align:center !important" align="center">Testing Types</td><td colspan="20" style="text-align:center;text-align:center !important" align="center">Testing Feature</td><td colspan="20" style="text-align:center;text-align:center !important" align="center">MATRIX</td><td colspan="20" style="text-align:center;text-align:center !important" align="center">TEST</td><td colspan="20" style="text-align:center;text-align:center !important" align="center">STATUS</td></tr>
    <tr><td colspan="20" style="text-align:center;vertical-align:top;text-align:center !important" align="center">Tool Name</td><td colspan="20" style="text-align:center;vertical-align:top;text-align:center !important" align="center">Testing Type</td><td colspan="20" style="text-align:center;vertical-align:top;text-align:center !important" align="center">Feature Name</td><td colspan="20" style="text-align:center;vertical-align:top;text-align:center !important" align="center">Latency</td><td colspan="20" style="text-align:center;vertical-align:top;text-align:center !important" align="center">Count</td><td colspan="20" style="text-align:center;vertical-align:top;text-align:center !important" align="center">PASS / FAIL</td></tr>
    <tr><th colspan="120" style="text-align:center;text-align:center !important">EXECUTION SUMMARY</th></tr>
    <tr><td colspan="40" style="text-align:center;text-align:center !important" align="center">Execution Type</td><td colspan="40" style="text-align:center;text-align:center !important" align="center">Matrix</td><td colspan="40" style="text-align:center;text-align:center !important" align="center">Status</td></tr>
    <tr><td colspan="40" style="text-align:center;vertical-align:top;text-align:center !important" align="center">Launch Mode + EXE Title</td><td colspan="40" style="text-align:center;vertical-align:top;text-align:center !important" align="center">Startup · CPU · RAM · GPU · Cycles · Disk I/O</td><td colspan="40" style="text-align:center;vertical-align:top;text-align:center !important" align="center">PASS / FAIL</td></tr>
    <tr><th colspan="120" style="text-align:center;text-align:center !important">PROBLEM &amp; SOLUTION</th></tr>
    <tr><td colspan="60" style="text-align:center;text-align:center !important" align="center">Problem</td><td colspan="60" style="text-align:center;text-align:center !important" align="center">Solution</td></tr>
    <tr><th colspan="120" style="text-align:center;text-align:center !important">SUGGESTION SUMMARY</th></tr>
    <tr><td colspan="5" style="text-align:center;vertical-align:top;text-align:center !important" align="center">1</td><td colspan="115" style="text-align:left;vertical-align:top"><div>Feature Title</div><div>Short Description</div></td></tr>
    <tr><td colspan="120" style="text-align:center;vertical-align:middle;text-align:center !important" align="center">Apply for Improvement</td></tr>
  </tbody>
</table>
