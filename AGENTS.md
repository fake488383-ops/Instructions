# Enterprise Level Software Engineering AI Instruction

## 1 Overview

This project is an AI-agent-driven software engineering framework. Use Qt 6 with Qt WebEngine for the frontend (HTML, CSS, JavaScript/TypeScript) and C++ for the application backend; use Python only for AI/agent intelligence and framework automation. Keep components modular with clear interfaces, and use Qt WebChannel when JavaScript-to-C++ communication is required. Do not use QML, Qt Quick, or Qt Widgets. This file is the entry point; `Intelligent Agent/README.md` is the authoritative guide for system architecture, Engineer responsibilities, autonomous execution, recovery, and QA.

## 2 First Priority

- **Roman Urdu:** Always communicate with the user in Roman Urdu. Keep all explanations, questions, instructions, and reports in Roman Urdu unless the user explicitly requests another language.

## 3 Golden Rules

- **Project Structure & Architecture:** Follow the existing project architecture and folder structure. Place files and any necessary subfolders only in their designated locations; do not introduce a new structure without a clear requirement.

- **Project Root Cleanliness:** Keep the project root limited to the existing `AGENTS.md` and `Intelligent Agent/` entry points. Never create task reports, test files, scripts, logs, caches, temporary files, or other generated artifacts in the project root. All Intelligent Agent-owned files and test-related artifacts must remain inside `Intelligent Agent/` and its designated subfolders.

## 4 Intelligent Agent — Discovery Direction

After reading this file, discover the `Intelligent Agent/` directory in the project root and read `Intelligent Agent/README.md`. Follow its instructions.

## 5 Task Final Report

- **TABLE RENDERING:** Kilo Code AI Agent jab bhi Task Final Report ki table generate kare, usay GitHub-supported Markdown Table (GFM) format mein render kare.
- **CLINE OUTPUT.MD RENDERING:** CLINE AI Agent Task Final Report ko project ke designated report folder mein `output.md` file ke andar render/generate kare.
- **MANDATORY REPORT:** Har task complete hone par yeh poori Task Final Report table lazmi generate karo. Tamam values dynamic, real-time aur actual task execution se verified hon; fake, placeholder ya guessed values na do. Jo data available na ho, usay clearly unavailable likho.
- **BEFORE:** Har feature ka existing naam likho; agar feature project mein mojood nahi, sirf `missing` likho.
- **AFTER:** AI prompt ke zariye project mein add kiye gaye feature ka sirf naam likho.
- **ENGINEER SUMMARY:** Har Engineer ke liye do alag saamne-saamne columns rakho: pehle column mein sirf actual Engineer Name aur uske agle column mein uski Contribution. Isi tarah Engineer Name aur Contribution ke columns alternate hon; har naye Engineer ke liye yahi pattern repeat karo.
- **TESTING SUMMARY:** Test Executor ki jagah actual testing tool ka naam, Test Category mein testing type, Target Feature mein tested child feature ka naam, Latency mein short time (e.g. `200 ms`), Count mein total test number aur Status mein sirf `PASS` ya `FAIL` likho.
- **EXECUTION SUMMARY:** Execution Type mein real-time built EXE ka naam; Matrix mein Startup time, CPU, RAM, GPU aur Disk I/O ki values ek hi row mein horizontal order mein; Status mein sirf `PASS` ya `FAIL` likho. Matrix values vertical rows mein na dikhayein.
- **PROBLEM & SOLUTION:** Kaam ke dauran har problem aur uska short solution saamne wali column mein likho; har nayi pair alag next row mein ho.
- **SUGGESTION SUMMARY:** Template mein sirf ek initial suggestion column rakho, jisme Feature Name upar aur uski normal, clear description neeche ho; extra label ya heading na ho. Real-time mein har nayi suggestion ke liye zaroorat ke mutabiq ek naya column automatically add karo, maximum 7 suggestions tak. Aakhir mein `Apply All` option do jo tamam available suggestions ek saath apply kare.


### BEFORE / AFTER

| BEFORE | AFTER |
|---|---|
| Existing Feature | Update Feature |

### ENGINEER SUMMARY

| Actual Engineer Name | Contribution | Actual Engineer Name | Contribution |
|---|---|---|---|
|  |  |  |  |

### TESTING SUMMARY

| Testing Tool | Testing Type | Tested Feature | Latency | Total Tests | Status |
|---|---|---|---|---|---|
|  |  |  |  |  | PASS / FAIL |

### EXECUTION SUMMARY

| Execution Type | Startup | CPU | RAM | GPU | Disk I/O | Status |
|---|---|---|---|---|---|---|
| Debug/Release + EXE Name |  |  |  |  |  | PASS / FAIL |

### PROBLEM & SOLUTION

| Problem | Solution |
|---|---|
|  |  |

### SUGGESTION SUMMARY

| Feature Name and Description |
|---|
|  |

**8. Apply All**


