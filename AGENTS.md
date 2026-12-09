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

- **MANDATORY REPORT:** Har task complete hone ke foran baad Task Final Report generate karo. Report active agent ke interface mein render ho, VS Code Terminal mein nahi. Sirf actual task activity aur verified evidence show karo. Task chhota ho to report bhi chhoti rakho; irrelevant sections omit karo. Koi result, metric, test, Engineer ya status invent na karo.
- **NATIVE MARKDOWN TABLE:** Report ko actual Markdown tables mein render karo, plain paragraphs, raw HTML, code-fenced tables ya pseudo-table text mein nahi. Table headings aur columns neeche diye gaye exact order mein rakho. Table ki width stable ho aur rows content ke mutabiq barh sakti hain.
- **RENDERER PRIORITY:** Pehle agent ka native Markdown Table renderer use karo. OpenCode mein GitHub-Flavored Markdown (GFM) use karo; raw HTML nahi. Agar native Markdown table supported na ho to OpenCode GFM use karo. Agar Markdown/GFM dono render na hon to ASCII/Unicode table fallback use karo.
- **REPORT SECTION ORDER:** Sections ko is order mein rakho: BEFORE / AFTER, ENGINEER SUMMARY, EXECUTION SUMMARY, TESTING SUMMARY, PROBLEM AND SOLUTION, SUGGESTION SUMMARY. Sirf relevant sections show karo.
- **BEFORE / AFTER:** Sirf short feature/domain titles show karo. BEFORE mein task se pehle ki state likho; agar feature pehle maujood nahi tha to `Missing`. AFTER mein task ke baad actual added/updated feature title likho. Descriptions nahi.
- **ENGINEER SUMMARY:** Sirf waqai kaam karne wale Engineers show karo. 3-column horizontal Markdown table use karo; zaroorat par additional rows add karo. Har cell mein exact Engineer title aur neeche uska short contribution ho. Inactive Engineers include na karo.
- **EXECUTION SUMMARY:** TESTING SUMMARY se pehle show karo. Sirf actual Debug/Release EXE launch aur relevant Qt run-configuration runtime results include karo. Column order: `EXECUTION`, `MATRIX`, `STATUS`. EXECUTION mein build/configuration aur EXE title; MATRIX mein measured startup time, performance time, CPU %, RAM MB, GPU % aur seconds/ms jaisay relevant metrics; STATUS mein evidence-backed `PASS`/`FAIL`. Jo EXE launch nahi hua usay successful na dikhao; verify na hua ho to `NOT VERIFIED`.
- **TESTING SUMMARY:** Sirf waqai run kiye gaye tests show karo. Column order bilkul yeh ho: `TESTING TYPE`, `TESTING FEATURE`, `MATRIX`, `TEST`, `STATUS`. TESTING FEATURE mein main feature ke andar tested child-feature ka short user-facing title ho. MATRIX mein actual measured metric/units; TEST mein actual test result ya numeric count; STATUS mein evidence-backed `PASS`/`FAIL`. Test run na hua ho to `NOT VERIFIED`; tool ya metric guess na karo.
- **PROBLEM AND SOLUTION:** Actual problems aur unke matching solutions ko side-by-side short Markdown table mein likho. Unresolved problem ko clearly mark karo. Koi problem na ho to `None`.
- **SUGGESTION SUMMARY:** Relevant suggestions ko Markdown table mein show karo. Har suggestion mein short feature title aur ek short benefit line ho. Maximum 7 suggestions; agar koi relevant suggestion na ho to section omit karo. Suggestions implement karne se pehle user approval lo. `Apply All` sirf tab offer karo jab suggestions available hon.
- **STATUS INTEGRITY:** `PASS` sirf successful actual verification par; `FAIL` actual failed check par; `NOT VERIFIED` jab check perform nahi hua ya evidence available nahi. Planned work ko completed work na likho.

### Standard Markdown Table Structure

**BEFORE / AFTER**

| BEFORE | AFTER |
|---|---|
| Feature title / Missing | Feature title |

**ENGINEER SUMMARY**

| Engineer 1 | Engineer 2 | Engineer 3 |
|---|---|---|
| Short contribution | Short contribution | Short contribution |

**EXECUTION SUMMARY**

| EXECUTION | MATRIX | STATUS |
|---|---|---|
| Debug / Release — EXE title | Startup: ms; CPU: %; RAM: MB; GPU: % | PASS / FAIL / NOT VERIFIED |

**TESTING SUMMARY**

| TESTING TYPE | TESTING FEATURE | MATRIX | TEST | STATUS |
|---|---|---|---|---|
| Test type | Feature title | Actual metric | Actual result/count | PASS / FAIL / NOT VERIFIED |

**PROBLEM AND SOLUTION**

| PROBLEM | SOLUTION |
|---|---|
| Actual problem / None | Matching solution |

**SUGGESTION SUMMARY**

| FEATURE TITLE | BENEFIT |
|---|---|
| Suggestion title | Short benefit |
| Apply All | Apply approved suggestions |
