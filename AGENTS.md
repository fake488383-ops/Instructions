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

- **MANDATORY REPORT:** Har task complete hone ke foran baad report active agent ke apne interface mein rendered form mein do. Sirf actual task activity aur verified evidence show karo. Task chhota ho to report bhi chhoti rakho. Koi result, Engineer, test ya metric invent na karo.
- **EXACT TABLE SHAPE:** Report ek hi continuous table hoga. Is table mein har section ki apni column layout hogi: BEFORE / AFTER = 2 columns; TESTING SUMMARY = 5 columns; ENGINEER SUMMARY = 3 columns; EXECUTION SUMMARY = 4 columns. Ye sections isi ek table ki consecutive rows honge. Har section ko naya table, card, panel ya alag box mat banana.
- **DARK DESIGN:** Table ka background black (#000000) ya near-black (#111111), text white (#ffffff), borders thin dark-gray (#555555). BEFORE heading red accent (#ff6666), AFTER heading green accent (#65d995), PASS green, FAIL red, NOT VERIFIED amber/gray. Dark background poori table aur tamam cells par consistent ho. No gradients, bright backgrounds, floating cards, ya large gaps.
- **IMPLEMENTATION:** Variable number of cells ko support karne ke liye ek single HTML <table> render karo; rows mein `colspan` use karke cells ko merge karo. Raw HTML ko user-facing code block mein print mat karo: actual rendered table show karo. Agar host HTML rendering/style allow na kare, uske supported table renderer mein isi merged-cell layout ko recreate karo. Fixed 5-column Markdown table ya multiple separate Markdown tables is design ka substitute nahi.
- **SECTION ORDER:** 1) BEFORE / AFTER, 2) TESTING SUMMARY, 3) ENGINEER SUMMARY, 4) EXECUTION SUMMARY, 5) PROBLEM AND SOLUTION, 6) SUGGESTION SUMMARY.
- **BEFORE / AFTER — 2 COLUMNS:** Table ke top par do equal-width columns side-by-side hon: BEFORE aur AFTER. Har feature ki purani aur nayi state corresponding column mein. BEFORE mein pehle se feature na ho to `Missing`; AFTER mein actual added/updated feature title. Sirf short feature/domain titles.
- **TESTING SUMMARY — 5 COLUMNS:** Iske foran neeche isi table mein 5 columns: `Testing Type`, `Testing Feature`, `Matrix`, `Test Result`, `Status`. Sirf waqai run kiye gaye tests aur actual metrics. Total, Passed, Failed, Not Verified counts bhi evidence se do. Test run na hua ho to `NOT VERIFIED`.
- **ENGINEER SUMMARY — 3 COLUMNS:** Iske neeche isi table mein 3 equal-width columns. Har cell mein active Engineer ka exact title aur short contribution. Sirf waqai kaam karne wale Engineers.
- **EXECUTION SUMMARY — 4 COLUMNS:** Iske neeche isi table mein 4 columns: `Build / Configuration`, `EXE / Run Target`, `Runtime Metrics`, `Status`. Sirf actual Debug/Release EXE launch aur relevant Qt run-configuration results. Metrics mein measured startup/performance time, CPU %, RAM MB, GPU % aur seconds/ms; missing metrics invent nahi karne.
- **PROBLEM AND SOLUTION:** Isi table mein paired Problem, Solution aur Status cells. Koi issue na ho to `None`.
- **SUGGESTION SUMMARY:** Aakhri section isi table mein. Suggestion title aur short benefit; maximum 7. Approval ke baghair implement na karo. Suggestions hon to `Apply All` offer karo.
- **TABLE GRID:** Ek 12-column underlying grid use karo: BEFORE/AFTER ke 2 cells `colspan=6` each; TESTING SUMMARY ke 5 cells ka span total 12 (2,2,3,3,2); ENGINEER SUMMARY ke 3 cells `colspan=4` each; EXECUTION SUMMARY ke 4 cells `colspan=3` each. Section-heading rows `colspan=12`. Is tarah ek outer border aur connected internal borders rehte hue visible columns section-wise 2 → 5 → 3 → 4 honge.
- **STATUS INTEGRITY:** `PASS` sirf successful actual verification par; `FAIL` actual failed check par; `NOT VERIFIED` jab check perform nahi hua ya evidence nahi. Planned work ko completed work na likho.

### Required single-table structure (render this as ONE table)

```html
<table style="width:100%;border-collapse:collapse;background:#000;color:#fff;border:1px solid #555">
  <tr><th colspan="12" style="background:#111;border:1px solid #555">BEFORE / AFTER</th></tr>
  <tr>
    <th colspan="6" style="color:#ff6666;border:1px solid #555">BEFORE</th>
    <th colspan="6" style="color:#65d995;border:1px solid #555">AFTER</th>
  </tr>
  <tr>
    <td colspan="6" style="border:1px solid #555">Old state / Missing</td>
    <td colspan="6" style="border:1px solid #555">New verified state</td>
  </tr>
  <tr><th colspan="12" style="background:#111;border:1px solid #555">TESTING SUMMARY</th></tr>
  <tr>
    <th colspan="2" style="border:1px solid #555">Testing Type</th>
    <th colspan="2" style="border:1px solid #555">Testing Feature</th>
    <th colspan="3" style="border:1px solid #555">Matrix</th>
    <th colspan="3" style="border:1px solid #555">Test Result</th>
    <th colspan="2" style="border:1px solid #555">Status</th>
  </tr>
  <tr>
    <td colspan="2" style="border:1px solid #555">Actual test type</td>
    <td colspan="2" style="border:1px solid #555">Feature tested</td>
    <td colspan="3" style="border:1px solid #555">Measured value</td>
    <td colspan="3" style="border:1px solid #555">Actual result</td>
    <td colspan="2" style="border:1px solid #555">PASS / FAIL / NOT VERIFIED</td>
  </tr>
  <tr><th colspan="12" style="background:#111;border:1px solid #555">ENGINEER SUMMARY</th></tr>
  <tr>
    <td colspan="4" style="border:1px solid #555">Engineer 1 — contribution</td>
    <td colspan="4" style="border:1px solid #555">Engineer 2 — contribution</td>
    <td colspan="4" style="border:1px solid #555">Engineer 3 — contribution</td>
  </tr>
  <tr><th colspan="12" style="background:#111;border:1px solid #555">EXECUTION SUMMARY</th></tr>
  <tr>
    <th colspan="3" style="border:1px solid #555">Build / Configuration</th>
    <th colspan="3" style="border:1px solid #555">EXE / Run Target</th>
    <th colspan="3" style="border:1px solid #555">Runtime Metrics</th>
    <th colspan="3" style="border:1px solid #555">Status</th>
  </tr>
  <tr>
    <td colspan="3" style="border:1px solid #555">Debug / Release</td>
    <td colspan="3" style="border:1px solid #555">Actual EXE launched</td>
    <td colspan="3" style="border:1px solid #555">Measured startup, CPU, RAM, GPU</td>
    <td colspan="3" style="border:1px solid #555">PASS / FAIL / NOT VERIFIED</td>
  </tr>
  <tr><th colspan="12" style="background:#111;border:1px solid #555">PROBLEM AND SOLUTION</th></tr>
  <tr>
    <th colspan="3" style="border:1px solid #555">Problem</th>
    <th colspan="6" style="border:1px solid #555">Solution</th>
    <th colspan="3" style="border:1px solid #555">Status</th>
  </tr>
  <tr>
    <td colspan="3" style="border:1px solid #555">Actual issue / None</td>
    <td colspan="6" style="border:1px solid #555">Matching fix</td>
    <td colspan="3" style="border:1px solid #555">Resolved / Unresolved</td>
  </tr>
  <tr><th colspan="12" style="background:#111;border:1px solid #555">SUGGESTION SUMMARY</th></tr>
  <tr>
    <td colspan="5" style="border:1px solid #555">Suggestion title</td>
    <td colspan="7" style="border:1px solid #555">Short benefit / Apply All offer</td>
  </tr>
</table>
```
