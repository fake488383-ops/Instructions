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
- **REPORT STRUCTURE:** Task Final Report sirf ek single, continuous table ho. Table ko center mein rakho aur left/right margins bilkul equal hon; tamam rows ek hi table ke andar aligned hon. Table ko alag tables, line-wise blocks, paragraphs ya sections mein split na karo. Top row mein `Before` aur `After` ke exactly 2 equal-width columns hon. Unke foran neeche `Engineer Summary` ki ek full-width row ho jo dono columns ki combined width cover kare aur center-aligned ho. Iske foran neeche exactly 4 equal-width columns hon: `Entry 1`, `Entry 2`, `Entry 3`, `Entry 4` ke liye. Chauthi entry bhi pehli teen ke saath isi row mein ho aur sab ki width barabar ho. In chaar entries ke foran neeche `Testing Summary` ki ek nayi full-width row ho jo poori table width cover kare aur center-aligned ho. Is title ke neeche pehle 4 equal-width testing boxes hon; unke foran neeche 4 mazeed equal-width testing detail boxes hon, jo upar wale 4 boxes ke bilkul barabar width aur alignment mein hon.
- **TABLE CONTENT:** Har relevant feature/change ko Before/After ke ek row mein compare karo. Left `Before` cell mein task se pehle ki actual state likho; right `After` cell mein task ke baad ki actual state likho. Agar feature pehle maujood nahi tha to `Missing` likho. Agar koi change nahi hua to actual unchanged state likho. Engineer Summary ke neeche 4 columns mein sirf relevant active Engineers ki actual summary entries rakho; inactive Engineers ya fabricated entries na dalo. `Actual contribution` ko alag column/field na banao.
- **TABLE RENDERING:** Ek semantic HTML table use karo jo centered ho aur dono taraf equal spacing rakhe (`width="90%"; margin-left:auto; margin-right:auto; table-layout:fixed`). Consistent 24-column grid use karo: `Before` aur `After` cells har ek `colspan="12"` hon; `Engineer Summary` aur `Testing Summary` title cells har ek `colspan="24"` aur center-aligned hon; Engineer Summary ke neeche 4 entry cells har ek `colspan="6"` hon; Testing Summary ke neeche pehle 4 testing boxes aur unke neeche 4 testing detail boxes hon; tamam 8 cells har ek `colspan="6"` hon. Is se har row ki total width exactly barabar rahegi aur tamam content ek hi table mein aligned rahega. Table ko rendered table ki tarah dikhana hai, raw HTML source ya code block ki tarah nahi. Koi gap, blank row, extra heading ya doosra table nahi. Agar renderer merged-cell table support na kare, to isi centered single-table layout ka supported rendered alternative use karo; raw source code user ko mat dikhao.
- **STATUS INTEGRITY:** PASS sirf successful actual verification par; FAIL actual failed check par; NOT VERIFIED jab check perform nahi hua ya evidence available nahi. Zaroori test/build/runtime status ko relevant cell mein short taur par mention karo. Planned work ko completed work na likho.
- **VISUAL STYLE:** Agent interface mein dark/black background, white text aur subtle gray borders use karo, agar renderer/theme support karta ho. Table centered ho aur left/right ki spacing equal ho; content ko alag line-wise tables mein mat todo.

<table width="90%" style="margin-left:auto;margin-right:auto;table-layout:fixed">
  <colgroup>
    <col width="4.1666%"/><col width="4.1666%"/><col width="4.1666%"/><col width="4.1666%"/><col width="4.1666%"/><col width="4.1666%"/><col width="4.1666%"/><col width="4.1666%"/><col width="4.1666%"/><col width="4.1666%"/><col width="4.1666%"/><col width="4.1666%"/><col width="4.1666%"/><col width="4.1666%"/><col width="4.1666%"/><col width="4.1666%"/><col width="4.1666%"/><col width="4.1666%"/><col width="4.1666%"/><col width="4.1666%"/><col width="4.1666%"/><col width="4.1666%"/><col width="4.1666%"/><col width="4.1666%"/>
  </colgroup>
  <thead>
    <tr><th colspan="12">Before</th><th colspan="12">After</th></tr>
  </thead>
  <tbody>
    <tr><td colspan="12">Actual previous state</td><td colspan="12">Actual updated state</td></tr>
    <tr><th colspan="24" style="text-align:center">Engineer Summary</th></tr>
    <tr><td colspan="6">Engineer entry 1</td><td colspan="6">Engineer entry 2</td><td colspan="6">Engineer entry 3</td><td colspan="6">Engineer entry 4</td></tr>
    <tr><th colspan="24" style="text-align:center">Testing Summary</th></tr>
    <tr><td colspan="6">Testing entry 1</td><td colspan="6">Testing entry 2</td><td colspan="6">Testing entry 3</td><td colspan="6">Testing entry 4</td></tr>
    <tr><td colspan="6">Testing detail 1</td><td colspan="6">Testing detail 2</td><td colspan="6">Testing detail 3</td><td colspan="6">Testing detail 4</td></tr>
  </tbody>
</table>
