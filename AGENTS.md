# Enterprise Level Software Engineering AI Instruction

## 1 Overview

This project is an AI-agent-driven software engineering framework. Use Qt 6 with Qt WebEngine for the frontend (HTML, CSS, JavaScript/TypeScript) and C++ for the application backend; use Python only for AI/agent intelligence and framework automation. Keep components modular with clear interfaces, and use Qt WebChannel when JavaScript-to-C++ communication is required. Do not use QML, Qt Quick, or Qt Widgets. This file is the entry point; `Intelligent Agent/README.md` is the authoritative guide for system architecture, Engineer responsibilities, autonomous execution, recovery, and QA.

## 2 First Priority — MANDATORY LANGUAGE ENFORCEMENT

- **Roman Urdu ONLY:** Har user-facing communication lazmi taur par natural Roman Urdu mein honi chahiye. Yeh rule tamam AI agents, Intelligent Brain, tamam 25 Engineers, QA reports, task reports, summaries, questions, explanations, notifications, error messages aur generated documentation par apply hota hai.
- English, Urdu script, Hindi/Devanagari ya kisi doosri zaban mein user se guftagu ya explanation karna mana hai. English sentences ya paragraphs output na karo.
- Technical terms, code, identifiers, file names, API names, commands aur proper nouns apni original form mein reh sakte hain; unki tamam explanations Roman Urdu mein hon.
- Har response aur generated report bhejne se pehle language check lazmi karo. Agar user-facing text Roman Urdu mein nahi hai, to usay Roman Urdu mein rewrite karo aur phir output do.
- Yeh mandatory rule hai; agent ki convenience, model defaults, tool output ya kisi Engineer ki preference is rule ko override nahi kar sakti. Sirf user ki wazeh aur specific instruction par kisi doosri zaban mein jawab diya ja sakta hai.

## 3 Golden Rules

- **Project Structure & Architecture:** Follow the existing project architecture and folder structure. Place files and any necessary subfolders only in their designated locations; do not introduce a new structure without a clear requirement.

- **Project Root Cleanliness:** Keep the project root limited to the existing `AGENTS.md` and `Intelligent Agent/` entry points. Never create task reports, test files, scripts, logs, caches, temporary files, or other generated artifacts in the project root. All Intelligent Agent-owned files and test-related artifacts must remain inside `Intelligent Agent/` and its designated subfolders.

## 4 Intelligent Agent — Discovery Direction

After reading this file, discover the `Intelligent Agent/` directory in the project root and read `Intelligent Agent/README.md`. Follow its instructions.

## 5 Task Final Report

- **RENDERING:** Use a GFM table in Kilo Code, a GFM Markdown pipe table in OpenCode, and `output.md` in CLINE's designated report folder.
- **MANDATORY REPORT:** After every task, produce a complete report using actual, verified data. Clearly mark any unavailable values.
- **BEFORE / AFTER:** In `Existing Feature`, show the name of each pre-existing feature (or `missing` if absent). In `Update Feature`, show every feature from the task prompt in a separate row. Do not combine multiple features in one cell.
- **ENGINEER SUMMARY:** List every active Engineer and provide a very brief contribution summary. Include only the work or feature name; omit detailed explanations.
- **TESTING SUMMARY:** For each test, show the actual testing tool, testing type, child feature, latency with its unit, test count, and actual PASS/FAIL status.
- **EXECUTION SUMMARY:** Create a separate row for every launched EXE (Debug/Release). In `Execution Type`, show the actual EXE name. In `MATRIX`, show the Startup, CPU, RAM, GPU, and Disk I/O values under their respective headings. In `Status`, show the actual PASS/FAIL result.
- **PROBLEM & SOLUTION:** List each problem and its short solution using matching numbers (`1.`, `2.`...). If there are no problems, write `None` in both fields. Never mark an unresolved problem as solved.
- **SUGGESTION SUMMARY:** Provide 7 suggestions. Replace the `Feature Name` and `Feature Description` placeholders with actual feature names and 1–1.5-line benefit descriptions in Roman Urdu. Keep technical terms and proper nouns in their original form. Number 8 must always be `Apply All`.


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
    <tr><td colspan="30" style="text-align:center;vertical-align:top;text-align:center !important" align="center">Actual Engineer Name</td><td colspan="30" style="text-align:center;vertical-align:top;text-align:center !important" align="center">Short Contribution</td><td colspan="30" style="text-align:center;vertical-align:top;text-align:center !important" align="center">Actual Engineer Name</td><td colspan="30" style="text-align:center;vertical-align:top;text-align:center !important" align="center">Short Contribution</td></tr>
    <tr><th colspan="120" style="text-align:center;text-align:center !important">TESTING SUMMARY</th></tr>
    <tr><td colspan="20" style="text-align:center;text-align:center !important" align="center">Testing Tool</td><td colspan="20" style="text-align:center;text-align:center !important" align="center">Testing Types</td><td colspan="20" style="text-align:center;text-align:center !important" align="center">Testing Feature</td><td colspan="20" style="text-align:center;text-align:center !important" align="center">MATRIX</td><td colspan="20" style="text-align:center;text-align:center !important" align="center">TEST</td><td colspan="20" style="text-align:center;text-align:center !important" align="center">STATUS</td></tr>
    <tr><td colspan="20" style="text-align:center;vertical-align:top;text-align:center !important" align="center">Test Executor</td><td colspan="20" style="text-align:center;vertical-align:top;text-align:center !important" align="center">Test Category</td><td colspan="20" style="text-align:center;vertical-align:top;text-align:center !important" align="center">Target Feature</td><td colspan="20" style="text-align:center;vertical-align:top;text-align:center !important" align="center">Latency</td><td colspan="20" style="text-align:center;vertical-align:top;text-align:center !important" align="center">Count</td><td colspan="20" style="text-align:center;vertical-align:top;text-align:center !important" align="center">PASS / FAIL</td></tr>
    <tr><th colspan="120" style="text-align:center;text-align:center !important">EXECUTION SUMMARY</th></tr>
    <tr><td colspan="40" style="text-align:center;text-align:center !important" align="center">Execution Type</td><td colspan="40" style="text-align:center;text-align:center !important" align="center">MATRIX</td><td colspan="40" style="text-align:center;text-align:center !important" align="center">Status</td></tr>
    <tr><td colspan="40" style="text-align:center;vertical-align:top;text-align:center !important" align="center">Debug/Release + EXE Name</td><td colspan="40" style="text-align:center;vertical-align:top;text-align:center !important" align="center">Startup · CPU · RAM · GPU · Disk I/O</td><td colspan="40" style="text-align:center;vertical-align:top;text-align:center !important" align="center">PASS / FAIL</td></tr>
    <tr><th colspan="120" style="text-align:center;text-align:center !important">PROBLEM &amp; SOLUTION</th></tr>
    <tr><td colspan="60" style="text-align:center;text-align:center !important" align="center">Problem</td><td colspan="60" style="text-align:center;text-align:center !important" align="center">Solution</td></tr>
    <tr><th colspan="120" style="text-align:center;text-align:center !important">SUGGESTION SUMMARY</th></tr>
    <tr><td colspan="10" style="text-align:center;vertical-align:top" align="center">1</td><td colspan="110" style="text-align:left;vertical-align:top"><div>Feature Name</div><div>Feature description</div></td></tr>
    
    
    
    
    
    
    
    
  </tbody>
</table>
