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

## 4 Automatic Roadmap Execution

- **Primary Entry Point:** This `AGENTS.md` is the original primary entry point. Whenever an AI Agent follows it, the agent must read and follow `Intelligent System/README.md` as the single authority for framework architecture, MCP connection, manual QA, automated QA, implementation, testing, verification and recovery.
- **Framework Location:** Keep all framework components inside `Intelligent System/`. Its core modules are `Manual QA/`, `Automation QA/`, and `MCP Server/`. Do not create a separate Engineer Team, Development Engineers roster, Connection Bridge, or duplicate MCP Server. Domain expertise (architecture, frontend, backend, AI/ML, security, performance, release, etc.) is a capability the connected AI Agent applies when relevant, not a requirement to create a separate Engineer folder or agent.
- **Execution Ownership:** The connected AI Agent performs actual source-code edits, shell commands, builds, application launches and fixes using its own tools and permissions. The Intelligent System coordinates the workflow and records evidence; MCP is the communication interface and does not independently perform arbitrary project execution or spawn provider-native subagents unless a real supported integration explicitly provides that capability.
- **Autonomous QA Loop:** After implementation, run applicable manual and automated checks. QA reports must identify reproducible failures and evidence; the AI Agent performs the fixes. Re-run the relevant tests after fixes. Do not report PASS without actual evidence, and clearly mark checks that were not run as NOT VERIFIED.
- **No False Capability Claims:** Configuration examples and scaffolding are not proof of a working MCP runtime, live agent connection, manual test, or automated test. Verify each capability in its actual host environment before marking it operational.
- **No Routine Confirmation:** Automatically perform applicable roadmap, setup and verification steps. Ask only when genuinely required permissions, credentials, or user decisions are missing.

## 5 Task Final Report

- **TASK FINAL REPORT:** Har task complete karne ke foran baad Task Final Report lazmi generate karo. Report real task activity se dynamically banao; rows, features, tests ya metrics ki koi fixed tadaad nahi. Sirf actual verified work aur evidence dikhao. Har entry short title/value mein ho; lambi descriptions na likho. Jo section ya result apply nahi hota, usay invent na karo.
- **OPENCODE REPORT RENDERER:** Active agent ka supported native Markdown/table renderer use karo. OpenCode ke liye GitHub-Flavored Markdown (GFM) use karo; raw HTML/markup output na karo.
- **CLINE REPORT RENDERER:** Cline must render every Task Final Report using this template as an ASCII table, not raw markup.
- **BEFORE / AFTER:** `BEFORE` mein sirf woh feature title ho jo task se pehle project mein maujood tha. `AFTER` mein woh feature title ho jis par agent ne actual kaam karke add/update kiya. Naya feature ho to `BEFORE: Missing`. Sirf short feature titles; koi description nahi.
- **TESTING SUMMARY:** Sirf waqai run kiye gaye tests dikhao. Test type, actual tool, tested feature, measured metric (agar available ho), test count aur evidence-backed `PASS`/`FAIL` status likho. Tool ya metric guess na karo. Jo test nahi hua usay performed na dikhao.
- **EXECUTION SUMMARY:** Sirf actual Debug/Release build ke EXE launch/runtime results dikhao. Build/configuration, EXE title aur measured runtime metrics likho. Build ya launch na hua ho to successful execution claim na karo.
- **PROBLEM AND SOLUTION:** Kaam ke dauran aane wali har actual problem aur uska matching solution side-by-side likho; unresolved problem ko clearly mark karo. Koi problem na ho to `None` likho.
- **SUGGESTION SUMMARY:** Sirf relevant, evidence-based suggestions; approval ke baghair implement na karo.
- **NO INVENTED ROLES:** Final report mein kisi Engineer ya QA role ko contributor tabhi dikhao jab waqai us role/capability ka kaam hua ho. Default workflow AI Agent-led hai; separate Engineer agents ka hona assume na karo.
