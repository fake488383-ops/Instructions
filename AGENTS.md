# Intelligent Development Framework — Agent Entry Point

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

- **Primary Entry Point:** This `AGENTS.md` is the only user-facing entry point for the Intelligent Development Framework. The user's single instruction `Follow AGENTS.md` is an execution command: automatically initialize, connect, develop, test, repair, recover, verify and produce one final readiness/task report by following `Intelligent System/AGENT_ROADMAP_AUTOMATION.md`.
- **Framework Location:** Keep all detailed development-framework instructions and components inside `Intelligent System/`, including `Engineers Teams/`, `Governance Engine/`, `MCP Server/`, `Agent Adapters/` and `Connection Bridge/`. Do not replace, shorten, rewrite or remove existing instructions in this `AGENTS.md`.
- **Autonomous Execution:** Automatically decide and perform the next required step until all applicable readiness and task gates pass. This includes MCP setup/connection, provider-native adapter discovery/create/repair/reuse, real Engineer activation, QA, defect repair, alternate-provider/model recovery, and final Governance verification. Do not ask the user to split this into prompts or repeat routine instructions. Ask only for a platform-enforced credential, permission, billing, consent or user-only action that cannot legally or technically be automated.

## 5 Task Final Report

- **TASK FINAL REPORT:** Har task complete karne ke foran baad Task Final Report lazmi generate karo. Report real task activity se dynamically banao; rows, Engineers, features, tests ya metrics ki koi fixed tadaad nahi. Sirf actual verified work aur evidence dikhao. Har entry short title/value mein ho; lambi descriptions na likho. Jo section ya result apply nahi hota, usay invent na karo.
- **OPENCODE REPORT RENDERER:** Active agent ka supported native Markdown/table renderer use karo. OpenCode ke liye GitHub-Flavored Markdown (GFM) use karo; raw HTML/markup output na karo.
- **CLINE REPORT RENDERER:** Cline must render every Task Final Report using this template as an ASCII table, not raw markup.
- **BEFORE / AFTER:** `BEFORE` mein sirf woh feature title ho jo task se pehle project mein maujood tha. `AFTER` mein woh feature title ho jis par agent ne actual kaam karke add/update kiya. Naya feature ho to `BEFORE: Missing`. Sirf short feature titles; koi description nahi.
- **ENGINEER SUMMARY:** Sirf woh Engineers dikhao jinhon ne waqai task par kaam kiya. 3-column horizontal layout rakho aur zaroorat par rows barhao. Har cell mein exact Engineer title aur neeche us feature/work ka bohat short contribution ho. Koi extra description ya inactive Engineer nahi.
- **TESTING SUMMARY:** Sirf waqai run kiye gaye tests dikhao. Column order: `TESTING TYPE` (test method/type), `TESTING TOOL` (actual tool ka exact naam), `TESTING FEATURE` (main feature ke andar tested child-feature title, jaise STT/TTS/microphone), `MATRIX` (short measured metric, jaise response time/latency in ms), `TEST` (actual numeric test count), `STATUS` (`PASS`/`FAIL`). Tool ya metric guess na karo. Pehle se maujood test/result ko evidence ke mutabiq rehne do; jo test nahi hua usay performed na dikhao.
- **EXECUTION SUMMARY:** Sirf actual Debug/Release build ke EXE launch/runtime results dikhao. `EXECUTION` mein build/configuration aur EXE title ho. `MATRIX` mein measured start time, CPU %, GPU %, RAM MB aur zaroori runtime metrics short units ke sath hon. `STATUS` sirf evidence-backed `PASS`/`FAIL` ho. Build ya launch na hua ho to successful execution claim na karo.
- **PROBLEM AND SOLUTION:** Kaam ke dauran aane wali har actual problem aur uska matching solution side-by-side likho; dono short hon. Unresolved problem ko clearly mark karo. Koi problem na ho to `None` likho.
- **SUGGESTION SUMMARY:** Har suggestion mein sirf short `FEATURE TITLE` aur neeche ek short line ho ke feature add karne se kya faida hoga. Sirf relevant, evidence-based suggestions; fixed count nahi. Approval ke baghair implement na karo.

