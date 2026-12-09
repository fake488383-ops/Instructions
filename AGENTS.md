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

- **MANDATORY REPORT:** Har task complete hone ke foran baad Task Final Report generate karo. Report active agent ke apne interface mein rendered Markdown table ki shakal mein ho, VS Code Terminal mein nahi. Sirf actual task activity aur verified evidence show karo. Task chhota ho to report bhi chhoti rakho; irrelevant rows omit karo. Koi result, Engineer, test ya metric invent na karo.
- **ONE CONTINUOUS TABLE — CONNECTED BOXES:** Poora report sirf ek hi continuous Markdown table mein banao. Table ko kisi section ke baad close karke dobara start mat karo. BEFORE / AFTER, SUMMARY TEST, ENGINEER SUMMARY, EXECUTION SUMMARY, TESTING SUMMARY, PROBLEM AND SOLUTION aur SUGGESTION SUMMARY sab isi ek table ki rows hon. Separate tables, cards, panels, boxes ya alag report blocks bilkul nahi. Section names isi table ke first column mein section-header rows ki tarah aayen; baqi cells khaali ya relevant data ke liye hon. Har row mein same columns aur same order maintain karo.
- **TABLE RENDERING:** Native rendered Markdown table use karo; raw HTML, code-fenced table, plain text ya pseudo-table nahi. OpenCode mein GitHub-Flavored Markdown (GFM) use karo. Table ke tamam cells visually ek doosre se connected hon. Renderer unsupported ho tabhi ASCII/Unicode fallback use karo.
- **FIXED TABLE COLUMNS:** Ek hi 5-column table poori report mein use karo: `SECTION`, `TYPE / ITEM`, `FEATURE / EXECUTION`, `MATRIX / CONTRIBUTION`, `STATUS / RESULT`. Kisi section ke liye columns ki tadaad ya order change na karo.
- **EXACT SECTION ORDER:** 1) BEFORE / AFTER, 2) SUMMARY TEST, 3) ENGINEER SUMMARY, 4) EXECUTION SUMMARY, 5) TESTING SUMMARY, 6) PROBLEM AND SOLUTION, 7) SUGGESTION SUMMARY. Isi order ko lazmi follow karo. Sirf task se relevant sections rakho, magar order kabhi change na karo.
- **BEFORE / AFTER:** Report ki pehli section. BEFORE aur AFTER ko isi table mein side-by-side comparison wali rows mein rakho. Sirf short feature/domain titles. BEFORE mein feature pehle se na ho to `Missing`; AFTER mein actual added/updated feature title. Unnecessary descriptions nahi.
- **SUMMARY TEST:** BEFORE / AFTER ke foran baad test ka compact overall snapshot do. Isi table mein total tests, Passed, Failed aur Not Verified counts aur overall test status show karo. Counts sirf actual executed tests se calculate karo; tests run na huay hon to `NOT VERIFIED`.
- **ENGINEER SUMMARY:** SUMMARY TEST ke baad sirf waqai kaam karne wale Engineers show karo. Har Engineer ki apni row; exact Engineer title aur short contribution. Inactive Engineers include na karo.
- **EXECUTION SUMMARY:** ENGINEER SUMMARY ke baad aur TESTING SUMMARY se pehle. Sirf actual Debug/Release EXE launch aur relevant Qt run-configuration runtime results. TYPE / ITEM mein build/configuration aur EXE title; MATRIX / CONTRIBUTION mein measured startup time, performance time, CPU %, RAM MB, GPU % aur relevant seconds/ms; STATUS / RESULT mein evidence-backed `PASS`, `FAIL` ya `NOT VERIFIED`.
- **TESTING SUMMARY:** Sirf waqai run kiye gaye tests. TYPE / ITEM mein testing type; FEATURE / EXECUTION mein short user-facing tested feature; MATRIX / CONTRIBUTION mein actual measured metric/units; STATUS / RESULT mein actual test result aur status. Tool/metric guess na karo. Test run na hua ho to `NOT VERIFIED`.
- **PROBLEM AND SOLUTION:** Har actual problem aur matching solution ko isi table ki row mein rakho. TYPE / ITEM mein `Problem`; FEATURE / EXECUTION mein short problem; MATRIX / CONTRIBUTION mein matching solution; STATUS / RESULT mein `Resolved` ya `Unresolved`. Koi problem na ho to `None`.
- **SUGGESTION SUMMARY:** Aakhri section. Relevant suggestions ki rows isi table mein add karo. FEATURE / EXECUTION mein short feature title; MATRIX / CONTRIBUTION mein short benefit. Maximum 7 suggestions. Approval ke baghair implement na karo. Suggestions hon to aakhri row mein `Apply All` offer karo.
- **STATUS INTEGRITY:** `PASS` sirf successful actual verification par; `FAIL` actual failed check par; `NOT VERIFIED` jab check perform nahi hua ya evidence available nahi. Planned work ko completed work na likho.

### One Continuous Connected Markdown Table — Required Layout

| SECTION | TYPE / ITEM | FEATURE / EXECUTION | MATRIX / CONTRIBUTION | STATUS / RESULT |
|---|---|---|---|---|
| **BEFORE / AFTER** | BEFORE | Feature title / Missing | — | — |
|  | AFTER | Feature title | — | — |
| **SUMMARY TEST** | Overall Test Summary | Total: actual count | Passed: actual count; Failed: actual count; Not Verified: actual count | Overall actual status |
| **ENGINEER SUMMARY** | Engineer title | Short contribution | — | Actual contribution status |
| **EXECUTION SUMMARY** | Debug / Release — EXE title | Startup time; performance time | CPU %; RAM MB; GPU %; seconds/ms | PASS / FAIL / NOT VERIFIED |
| **TESTING SUMMARY** | Testing type | Short tested feature | Actual metric and unit | Actual result / PASS / FAIL / NOT VERIFIED |
| **PROBLEM AND SOLUTION** | Problem | Short actual problem | Matching solution | Resolved / Unresolved |
| **SUGGESTION SUMMARY** | Suggestion | Feature title | Short benefit | Proposed |
|  | Apply All | Approved suggestions | — | Awaiting approval |
