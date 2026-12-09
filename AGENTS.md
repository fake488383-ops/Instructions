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

- **Primary Entry Point:** This `AGENTS.md` is the original primary entry point. Whenever an AI Agent follows it, the agent must read and follow `Intelligent System/AGENT_ROADMAP_AUTOMATION.md` as the single unified authority for Engineers, Governance, adapters, MCP, implementation, testing, verification, recovery and development-framework rules.
- **Framework Location:** Keep all detailed development-framework instructions and components inside `Intelligent System/`, including `Engineers Teams/`, `Governance Engine/`, `MCP Server/`, `Agent Adapters/` and `Connection Bridge/`. Do not replace, shorten, rewrite or remove existing instructions in this `AGENTS.md`.
- **Autonomous Execution:** Automatically perform all applicable roadmap automation, setup, connections and execution steps. Do not ask the user to repeat routine instructions; ask only when genuinely required user permission or credentials are needed.

## 5 Task Final Report

- **MANDATORY REPORT:** Har task complete hone ke foran baad Task Final Report generate karo. Report active agent ke apne interface mein rendered Markdown table ki shakal mein ho, VS Code Terminal mein nahi. Sirf actual task activity aur verified evidence show karo. Task chhota ho to irrelevant rows omit karo. Koi result, Engineer, test ya metric invent na karo.
- **ONE CONTINUOUS TABLE — CONNECTED BOXES:** Poora report sirf ek hi continuous native Markdown table mein banao. Table ko kisi section ke baad close karke dobara start mat karo. BEFORE / AFTER, SUMMARY TEST, ENGINEER SUMMARY, EXECUTION SUMMARY, TESTING SUMMARY, PROBLEM AND SOLUTION aur SUGGESTION SUMMARY sab isi table ki rows hon. Separate tables, cards, panels ya alag report blocks bilkul nahi. Har section ka heading isi table ke andar apni row mein aaye.
- **TABLE RENDERING:** Native rendered Markdown table / GFM use karo; raw HTML, code-fenced table, plain text ya pseudo-table nahi. OpenCode mein GitHub-Flavored Markdown (GFM) use karo. Table ke tamam cells visually connected hon. Report agent ke apne interface mein render ho, VS Code Terminal mein nahi.
- **FIXED TABLE WIDTH:** Poore report mein exactly 5 columns aur same column boundaries maintain karo taa-ke table ki width consistent rahe aur height rows ke sath grow kare. Markdown mein merged cells ya per-row variable column count supported nahi. Jis section ko 2 ya 3 columns chahiye, uske specified columns ko left se use karo aur remaining cells khaali rakho. Extra columns add mat karo aur section ko alag table mein mat todo.
- **SECTION ORDER:** 1) BEFORE / AFTER, 2) SUMMARY TEST, 3) ENGINEER SUMMARY, 4) EXECUTION SUMMARY, 5) TESTING SUMMARY, 6) PROBLEM AND SOLUTION, 7) SUGGESTION SUMMARY. Isi order ko lazmi follow karo.
- **BEFORE / AFTER:** Report ki pehli section. BEFORE aur AFTER ko ek hi row mein side-by-side comparison ke taur par rakho: pehle BEFORE label aur uski state, phir AFTER label aur uski state. Sirf short feature/domain titles. BEFORE mein feature pehle se na ho to `Missing`; AFTER mein actual added/updated feature title. BEFORE label ko red accent aur AFTER / verified-success ko green accent do, agar agent interface theme support karta ho.
- **SUMMARY TEST:** BEFORE / AFTER ke foran baad compact overall test snapshot do. Total tests, Passed, Failed aur Not Verified counts aur overall test status show karo. Counts sirf actual executed tests se calculate karo; tests run na huay hon to `NOT VERIFIED`.
- **ENGINEER SUMMARY:** SUMMARY TEST ke baad. Is section mein 3 logical columns hon: `Engineer Title`, `Contribution`, `Result`. Har Engineer ki apni row; exact Engineer title aur short contribution. Inactive Engineers include na karo. Fixed 5-column table ke baqi 2 cells khaali rakho.
- **EXECUTION SUMMARY:** ENGINEER SUMMARY ke baad aur TESTING SUMMARY se pehle. Is section mein 3 logical columns hon: `Execution Type`, `Matrix`, `Status`. Sirf actual Debug EXE launch, Release EXE launch aur doosre relevant Qt run-configuration runtime results. Matrix mein measured startup time, performance time, CPU %, RAM MB, GPU % aur relevant seconds/ms. Missing metrics invent na karo. Fixed table ke baqi 2 cells khaali rakho.
- **TESTING SUMMARY:** Sirf waqai run kiye gaye tests. Exactly 5 columns: `Testing Type`, `Testing Feature`, `Matrix`, `Test`, `Status`. Feature short aur user-facing ho; Matrix mein actual measured metrics/units; Test mein actual test result. Test run na hua ho to `NOT VERIFIED`.
- **PROBLEM AND SOLUTION:** Har actual problem aur matching solution ko isi table mein paired row mein rakho. 2 logical columns: `Problem`, `Solution`; baqi 3 cells khaali. Koi problem na ho to `None`.
- **SUGGESTION SUMMARY:** Aakhri section. Maximum 7 suggestions; feature titles aur short benefits. Suggestions hon to aakhri row mein `Apply All` offer karo. Approval ke baghair implement na karo.
- **VISUAL STYLE:** Agent interface mein dark/black background, white text aur subtle gray borders use karo. BEFORE ko red accent aur AFTER / verified success ko green accent do. Ye styling renderer/theme settings se ho; Markdown mein HTML/CSS inject na karo.
- **STATUS INTEGRITY:** `PASS` sirf successful actual verification par; `FAIL` actual failed check par; `NOT VERIFIED` jab check perform nahi hua ya evidence available nahi. Planned work ko completed work na likho.

### One Continuous Connected Markdown Table — Required Layout

| SECTION / BEFORE | TYPE / AFTER | FEATURE / EXECUTION | MATRIX / CONTRIBUTION | STATUS / RESULT |
|---|---|---|---|---|
| **BEFORE / AFTER** | **BEFORE:** Missing / old feature | **AFTER:** Actual updated feature | — | — |
| **SUMMARY TEST** | Overall Test Summary | Total: actual count | Passed: actual; Failed: actual; Not Verified: actual | Overall actual status |
| **ENGINEER SUMMARY** | Engineer Title | Contribution | Result |  |
|  | Frontend Engineer | Short actual contribution | Complete / actual status |  |
| **EXECUTION SUMMARY** | Execution Type | Matrix | Status |  |
|  | Debug EXE launch | Startup: actual; CPU: actual%; RAM: actual MB | PASS / FAIL / NOT VERIFIED |  |
|  | Release EXE launch | Startup: actual; CPU: actual%; RAM: actual MB | PASS / FAIL / NOT VERIFIED |  |
| **TESTING SUMMARY** |  |  |  |  |
| Testing Type | Testing Feature | Matrix | Test | Status |
| UI Testing | Main Interface | Actual measured metrics | Actual result | PASS / FAIL / NOT VERIFIED |
| **PROBLEM AND SOLUTION** | Problem | Solution | Status |  |
|  | Actual problem / None | Matching solution / Not required | Resolved / Unresolved / — |  |
| **SUGGESTION SUMMARY** | Feature title | Short benefit | Proposed |  |
|  | Apply All | Approved suggestions | Awaiting approval |  |
