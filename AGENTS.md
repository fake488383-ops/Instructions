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

- **MANDATORY REPORT:** Har task complete hone ke foran baad Task Final Report generate karo. Report active agent ke apne interface mein rendered table ki shakal mein ho, VS Code Terminal mein nahi. Sirf actual task activity aur verified evidence show karo. Task chhota ho to irrelevant rows omit karo. Koi result, Engineer, test ya metric invent na karo.
- **REPORT STRUCTURE:** Task Final Report ek hi continuous table ho. Sab se upar `Before` aur `After` ke exactly 2 columns hon. Inke foran neeche ek full-width row ho jismein `Engineer Summary` title horizontally aur center-aligned ho; yeh row dono upar wale columns ki poori width cover kare. Is title row ke foran neeche exactly 3 equal-width columns hon, jin mein relevant active Engineers ki actual summary entries di jayen. Engineer Summary title ko teen columns mein repeat na karo.
- **TABLE CONTENT:** Har relevant feature/change ko Before/After ke ek row mein compare karo. Left `Before` cell mein task se pehle ki actual state likho; right `After` cell mein task ke baad ki actual state likho. Agar feature pehle maujood nahi tha to `Missing` likho. Agar koi change nahi hua to actual unchanged state likho. Neeche ke 3 Engineer Summary columns mein sirf task mein waqai kaam karne wale Engineers ki entries rakho; inactive Engineers ya fabricated entries na dalo. `Actual contribution` ko alag column/field na banao.
- **TABLE RENDERING:** Is exact merged-cell layout ke liye ek semantic HTML table use karo: `colspan="2"` se centered `Engineer Summary` title row banao, aur uske neeche 3 columns rakho. Table ko rendered table ki tarah dikhana hai, raw HTML source ya code block ki tarah nahi. Before/After aur Engineer Summary ke darmiyan koi blank row, paragraph, heading, spacer ya visual gap nahi hona chahiye. Agar agent ka renderer merged HTML table support na kare, to renderer-supported table layout use karo jo isi visual structure ko preserve kare; raw source code user ko mat dikhao.
- **STATUS INTEGRITY:** PASS sirf successful actual verification par; FAIL actual failed check par; NOT VERIFIED jab check perform nahi hua ya evidence available nahi. Zaroori test/build/runtime status ko relevant cell mein short taur par mention karo. Planned work ko completed work na likho.
- **VISUAL STYLE:** Agent interface mein dark/black background, white text aur subtle gray borders use karo, agar renderer/theme support karta ho. Table ke andar HTML/CSS styling inject na karo; sirf merged-cell structure aur center alignment ke liye semantic table markup use karo.

<table>
  <thead>
    <tr><th>Before</th><th>After</th></tr>
  </thead>
  <tbody>
    <tr><td>Actual previous state</td><td>Actual updated state</td></tr>
    <tr><th colspan="2" style="text-align:center">Engineer Summary</th></tr>
    <tr><td>Engineer entry 1</td><td>Engineer entry 2</td><td>Engineer entry 3</td></tr>
  </tbody>
</table>
