# Enterprise Level Software Engineering AI Instruction

## 1 Overview

This project is an AI-agent-driven software engineering framework. Use Qt 6 with Qt WebEngine for the frontend (HTML, CSS, JavaScript/TypeScript) and C++ for the application backend; use Python only for AI/agent intelligence and framework automation. Keep components modular with clear interfaces, and use Qt WebChannel when JavaScript-to-C++ communication is required. Do not use QML, Qt Quick, or Qt Widgets. This file is the entry point; `Intelligent Agent/README.md` is the authoritative guide for system architecture, Engineer responsibilities, autonomous execution, recovery, and QA.

## 2 First Priority

- **Roman Urdu:** Always communicate with the user in Roman Urdu. Keep all explanations, questions, instructions, and reports in Roman Urdu unless the user explicitly requests another language.

## 3 Golden Rules

- **Project Structure & Architecture:** Follow the existing project architecture and folder structure. Place files and any necessary subfolders only in their designated locations; do not introduce a new structure without a clear requirement.

- **Project Root Cleanliness:** Keep the project root limited to the existing `AGENTS.md` and `Intelligent Agent/` entry points. Never create task reports, test files, scripts, logs, caches, temporary files, or other generated artifacts in the project root. All Intelligent Agent-owned files and test-related artifacts must remain inside `Intelligent Agent/` and its designated subfolders.

## 4 Intelligent Agent — Discovery Direction

After reading this file, discover the `Intelligent Agent/` directory in the project root and read `Intelligent Agent/README.md`. Follow its authoritative documentation map and workflow. The `Intelligent Agent/` is the operational orchestrator: it analyzes tasks, coordinates and activates the 25 Engineers, assigns implementation work, tracks execution, routes defects, and coordinates recovery and QA. The `Intelligent Engine/` is the central governance and verification authority: it monitors execution, audits evidence, enforces governance, and evaluates quality and readiness gates; it does not orchestrate tasks or dispatch Engineers. The `MCP Server/` provides the connection gateway and authorized capabilities between the connected AI Agent and the Intelligent System; it does not own orchestration. Use their respective documentation as directed by `Intelligent Agent/README.md`.

## 5 Task Final Report

- **MANDATORY REPORT:** Har task complete hone par yeh poori Task Final Report table lazmi generate karo. Tamam values dynamic, real-time aur actual task execution se verified hon; fake, placeholder ya guessed values na do. Jo data available na ho, usay clearly unavailable likho.
- **BEFORE:** Har feature ka existing naam likho; agar feature project mein mojood nahi, sirf `missing` likho.
- **AFTER:** AI prompt ke zariye project mein add kiye gaye feature ka sirf naam likho.
- **ENGINEER SUMMARY:** Har column mein 4 Engineers tak dikhayein; har Engineer ke liye Team se uska actual naam aur uske kaam ka bohat short description likhein. 4 se zyada Engineers hon to agla column add karein.
- **TESTING SUMMARY:** Test Executor ki jagah actual testing tool ka naam, Test Category mein testing type, Target Feature mein tested child feature ka naam, Latency mein short time (e.g. `200 ms`), Count mein total test number aur Status mein sirf `PASS` ya `FAIL` likho.
- **EXECUTION SUMMARY:** Execution Type mein real-time built EXE ka naam; Matrix mein Startup time, CPU, RAM, GPU aur Disk I/O ki values ek hi row mein horizontal order mein; Status mein sirf `PASS` ya `FAIL` likho. Matrix values vertical rows mein na dikhayein.
- **PROBLEM & SOLUTION:** Kaam ke dauran har problem aur uska short solution saamne wali column mein likho; har nayi pair alag next row mein ho.
- **SUGGESTION SUMMARY:** Kul 7 suggestions do; har suggestion mein feature ka naam aur uska short benefit description likho. Suggestions ko 1 se 7 tak alag rows mein dikhayo; number 8 par `Apply All` ho, jise select karne se tamam 7 suggestions ek saath apply hon.


<table width="90%" align="center" style="width:90%;margin-left:auto;margin-right:auto;table-layout:fixed;border-top:none">
  <colgroup>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
    <col width="0.8333%"/>
  </colgroup>
  <thead style="text-align:center">
    <tr><th colspan="60" style="text-align:center;text-align:center !important">BEFORE</th><th colspan="60" style="text-align:center;text-align:center !important">AFTER</th></tr>
  </thead>
  <tbody>
    <tr><td colspan="60" align="center" style="vertical-align:middle;text-align:center !important">Existing Feature</td><td colspan="60" align="center" style="vertical-align:middle;text-align:center !important">Update Feature</td></tr>
    <tr><th colspan="120" style="text-align:center;text-align:center !important">ENGINEER SUMMARY</th></tr>
    <tr><td colspan="30" style="text-align:center;vertical-align:top;text-align:center !important" align="center"><div>Engineer Title</div><div>Short Contribution</div></td><td colspan="30" style="text-align:center;vertical-align:top;text-align:center !important" align="center"><div>Engineer Title</div><div>Short Contribution</div></td><td colspan="30" style="text-align:center;vertical-align:top;text-align:center !important" align="center"><div>Engineer Title</div><div>Short Contribution</div></td><td colspan="30" style="text-align:center;vertical-align:top;text-align:center !important" align="center"><div>Engineer Title</div><div>Short Contribution</div></td></tr>
    <tr><th colspan="120" style="text-align:center;text-align:center !important">TESTING SUMMARY</th></tr>
    <tr><td colspan="20" style="text-align:center;text-align:center !important" align="center">Testing Tool</td><td colspan="20" style="text-align:center;text-align:center !important" align="center">Testing Types</td><td colspan="20" style="text-align:center;text-align:center !important" align="center">Testing Feature</td><td colspan="20" style="text-align:center;text-align:center !important" align="center">MATRIX</td><td colspan="20" style="text-align:center;text-align:center !important" align="center">TEST</td><td colspan="20" style="text-align:center;text-align:center !important" align="center">STATUS</td></tr>
    <tr><td colspan="20" style="text-align:center;vertical-align:top;text-align:center !important" align="center">Test Executor</td><td colspan="20" style="text-align:center;vertical-align:top;text-align:center !important" align="center">Test Category</td><td colspan="20" style="text-align:center;vertical-align:top;text-align:center !important" align="center">Target Feature</td><td colspan="20" style="text-align:center;vertical-align:top;text-align:center !important" align="center">Latency</td><td colspan="20" style="text-align:center;vertical-align:top;text-align:center !important" align="center">Count</td><td colspan="20" style="text-align:center;vertical-align:top;text-align:center !important" align="center">PASS / FAIL</td></tr>
    <tr><th colspan="120" style="text-align:center;text-align:center !important">EXECUTION SUMMARY</th></tr>
    <tr><td colspan="40" style="text-align:center;text-align:center !important" align="center">Execution Type</td><td colspan="40" style="text-align:center;text-align:center !important" align="center">Matrix</td><td colspan="40" style="text-align:center;text-align:center !important" align="center">Status</td></tr>
    <tr><td colspan="40" style="text-align:center;vertical-align:top;text-align:center !important" align="center">Debug/Release + EXE Name</td><td colspan="40" style="text-align:center;vertical-align:top;text-align:center !important" align="center">Startup · CPU · RAM · GPU · Disk I/O</td><td colspan="40" style="text-align:center;vertical-align:top;text-align:center !important" align="center">PASS / FAIL</td></tr>
    <tr><th colspan="120" style="text-align:center;text-align:center !important">PROBLEM &amp; SOLUTION</th></tr>
    <tr><td colspan="60" style="text-align:center;text-align:center !important" align="center">Problem</td><td colspan="60" style="text-align:center;text-align:center !important" align="center">Solution</td></tr>
    <tr><th colspan="120" style="text-align:center;text-align:center !important">SUGGESTION SUMMARY</th></tr>
    <tr><td colspan="120" style="text-align:left;vertical-align:top">1. Feature Name — Short Description</td></tr>
    <tr><td colspan="120" style="text-align:left;vertical-align:top">2. Feature Name — Short Description</td></tr>
    <tr><td colspan="120" style="text-align:left;vertical-align:top">3. Feature Name — Short Description</td></tr>
    <tr><td colspan="120" style="text-align:left;vertical-align:top">4. Feature Name — Short Description</td></tr>
    <tr><td colspan="120" style="text-align:left;vertical-align:top">5. Feature Name — Short Description</td></tr>
    <tr><td colspan="120" style="text-align:left;vertical-align:top">6. Feature Name — Short Description</td></tr>
    <tr><td colspan="120" style="text-align:left;vertical-align:top">7. Feature Name — Short Description</td></tr>
    <tr><td colspan="120" style="text-align:center;vertical-align:middle;text-align:center !important" align="center">8. Apply All</td></tr>
  </tbody>
</table>
