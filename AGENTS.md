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

- **STANDARD FORMAT:** Har task ke baad ek concise Task Final Report banao. Default aur preferred format native **Markdown GFM tables** hai. Table ko rendered table ki tarah output karo, raw HTML, code block ke andar Markdown, ya plain-text table nahi. Ye standard tamam coding agents par apply hota hai.
- **RENDERER FALLBACK:** Pehle native Markdown/GFM table use karo. Agar active agent ka interface Markdown table render nahi kar sakta, tab supported native table renderer use karo; agar woh bhi available na ho to ASCII table fallback. OpenCode mein GFM table use karo. Cline aur doosre agents bhi Markdown table support karte hon to wahi use karein; ASCII sirf unsupported hone par.
- **DYNAMIC SCOPE:** Sections aur rows task ke mutabiq rakho. Engineers, features, tests, metrics ya suggestions ki fixed tadaad nahi. Sirf actual work aur verified evidence dikhao. Jo section apply nahi hota usay omit karo; chhote task ke liye report bhi chhoti rakho.
- **BEFORE / AFTER:** Is standard table mein sirf short feature titles hon. `BEFORE` mein task se pehle ki state; naya feature ho to `Missing`. `AFTER` mein actual add/update kiya gaya feature.
  
  | BEFORE | AFTER |
  |---|---|
  | [Existing feature title / Missing] | [Added or updated feature title] |

- **ENGINEER SUMMARY:** Sirf actual contributors. 3-column horizontal Markdown table; har cell mein exact Engineer title aur neeche uska short contribution. Zaroorat ke mutabiq rows barhao.
  
  | ENGINEER 1 | ENGINEER 2 | ENGINEER 3 |
  |---|---|---|
  | [Short contribution] | [Short contribution] | [Short contribution] |

- **EXECUTION SUMMARY:** Sirf actual Debug/Release ya doosre configured EXE launch/runtime results. Build ya launch nahi hua to success claim na karo.
  
  | EXECUTION | MATRIX | STATUS |
  |---|---|---|
  | [Build/configuration + EXE title] | [Measured startup time, CPU %, GPU %, RAM MB, runtime] | [PASS/FAIL/NOT RUN/NOT VERIFIED] |

- **TESTING SUMMARY:** Sirf waqai run kiye gaye tests. Tool aur metrics exact evidence se lo; guess na karo.
  
  | TESTING TYPE | TESTING TOOL | TESTING FEATURE | MATRIX | TEST | STATUS |
  |---|---|---|---|---:|---|
  | [Method/type] | [Exact tool] | [Feature/child-feature] | [Measured metric + unit] | [Actual count] | [PASS/FAIL] |

- **PROBLEM AND SOLUTION:** Actual problems aur unke matching solutions side-by-side. Unresolved issue ko clearly mark karo. Koi problem na ho to `None`.
  
  | PROBLEM | SOLUTION |
  |---|---|
  | [Actual issue / None] | [Applied fix / Unresolved / —] |

- **SUGGESTION SUMMARY:** Sirf relevant, evidence-based suggestions. Har row mein short feature title aur uska short faida; approval ke baghair implement na karo.
  
  | FEATURE TITLE | BENEFIT |
  |---|---|
  | [Suggested feature] | [Short expected benefit] |

- **TRUTHFUL STATUS:** Sirf evidence-backed `PASS`, `FAIL`, `PARTIAL`, `BLOCKED`, `NOT RUN`, `NOT VERIFIED` ya `NOT APPLICABLE` use karo. Unrun tests, unmeasured metrics, inactive Engineers ya unverified EXE launches ko report mein performed/successful mat dikhao.
