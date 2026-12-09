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

- **MANDATORY REPORT:** Har task complete hone ke foran baad report active agent ke apne interface mein rendered native Markdown table ki shakal mein do. Sirf actual task activity aur verified evidence show karo. Task chhota ho to report bhi chhoti rakho. Koi result, Engineer, test ya metric invent na karo.
- **NATIVE MARKDOWN ONLY:** Sirf native Markdown (GFM) table use karo. HTML, `<table>`, `<tr>`, `<td>`, `colspan`, CSS, JSX ya code-fenced table markup bilkul mat likho. Table ko code block mein mat dikhana; agent interface mein actual rendered Markdown table show karo.
- **ONE VERTICAL TABLE:** BEFORE / AFTER se le kar SUGGESTION SUMMARY tak tamam sections ko ek hi continuous Markdown table mein vertically stack karo. Har section pichle section ke foran neeche isi table ke andar aaye. Koi separate table, card, panel ya side-by-side layout nahi.
- **UNIFORM SIZE:** Poori report ek hi table hogi aur har row mein exactly 5 columns honge, taa-ke table ki width aur size consistent rahe. Markdown mein merged cells ya per-row column widths possible nahi. Jis section ko 2, 3 ya 4 columns chahiye, uske required columns left se use karo aur remaining cells khaali rakho. Section heading apni alag row mein pehle cell mein likho aur baqi 4 cells khaali rakho. Section heading ke neeche us section ka column-header row aur data rows rakho.
- **SECTION ORDER:** 1) BEFORE / AFTER, 2) ENGINEER SUMMARY, 3) EXECUTION SUMMARY, 4) TESTING SUMMARY, 5) PROBLEM AND SOLUTION, 6) SUGGESTION SUMMARY.
- **BEFORE / AFTER:** Exactly 2 active columns: `BEFORE`, `AFTER`; baqi 3 cells khaali. Har feature ki purani aur nayi state corresponding column mein likho. BEFORE mein pehle se feature na ho to `Missing`; AFTER mein actual added/updated feature title. Sirf short feature/domain titles.
- **ENGINEER SUMMARY:** Exactly 3 active columns: `Engineer Title`, `Contribution`, `Result`; baqi 2 cells khaali. Har active Engineer ka exact title aur short contribution do. Sirf waqai kaam karne wale Engineers.
- **EXECUTION SUMMARY:** Exactly 4 active columns: `Build / Configuration`, `EXE / Run Target`, `Runtime Metrics`, `Status`; aakhri cell khaali. Sirf actual Debug/Release EXE launch aur relevant Qt run-configuration results. Metrics mein measured startup/performance time, CPU %, RAM MB, GPU % aur seconds/ms; missing metrics invent nahi karne.
- **TESTING SUMMARY:** Tamam 5 columns use karo: `Testing Type`, `Testing Feature`, `Matrix`, `Test Result`, `Status`. Sirf waqai run kiye gaye tests aur actual metrics. Total, Passed, Failed, Not Verified counts bhi evidence se do. Test run na hua ho to `NOT VERIFIED`.
- **PROBLEM AND SOLUTION:** Exactly 3 active columns: `Problem`, `Solution`, `Status`; aakhri 2 cells khaali. Koi issue na ho to `None`.
- **SUGGESTION SUMMARY:** Exactly 2 active columns: `Suggestion`, `Benefit`; baqi 3 cells khaali. Maximum 7 suggestions. Approval ke baghair implement na karo. Suggestions hon to `Apply All` offer karo.
- **RENDERING:** Markdown table ka visual theme active agent interface control karega. Dark theme available ho to dark background, readable text aur subtle borders use karo; Markdown source mein HTML/CSS styling inject mat karo.
- **STATUS INTEGRITY:** `PASS` sirf successful actual verification par; `FAIL` actual failed check par; `NOT VERIFIED` jab check perform nahi hua ya evidence nahi. Planned work ko completed work na likho.

### Required single vertically stacked native Markdown table

| **TASK FINAL REPORT — BEFORE / AFTER** |  |  |  |  |
|---|---|---|---|---|
| BEFORE | AFTER |  |  |  |
| Missing feature | Implemented feature |  |  |  |
| **ENGINEER SUMMARY** |  |  |  |  |
| Engineer Title | Contribution | Result |  |  |
| Frontend Engineer | UI implementation | Complete |  |  |
| **EXECUTION SUMMARY** |  |  |  |  |
| Build / Configuration | EXE / Run Target | Runtime Metrics | Status |  |
| Debug | Actual EXE launch | Measured values only | NOT VERIFIED |  |
| **TESTING SUMMARY** |  |  |  |  |
| Testing Type | Testing Feature | Matrix | Test Result | Status |
| UI Testing | Main Interface | Actual measured values | Actual result | NOT VERIFIED |
| **PROBLEM AND SOLUTION** |  |  |  |  |
| Problem | Solution | Status |  |  |
| None | Not required | — |  |  |
| **SUGGESTION SUMMARY** |  |  |  |  |
| Suggestion | Benefit |  |  |  |
| Improve interface | Better usability |  |  |  |
