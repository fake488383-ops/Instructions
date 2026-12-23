# Enterprise Level Software Engineering AI Instruction

## 1 Overview

This project is an AI-agent-driven software engineering framework. Use Qt 6 with Qt WebEngine for the frontend (HTML, CSS, JavaScript/TypeScript) and C++ for the application backend; use Python only for AI/agent intelligence and framework automation. Keep components modular with clear interfaces, and use Qt WebChannel when JavaScript-to-C++ communication is required. Do not use QML, Qt Quick, or Qt Widgets. This file is the entry point; `Intelligent Agent/README.md` is the authoritative guide for system architecture, Engineer responsibilities, autonomous execution, recovery, and QA.

## 2 First Priority

- **Roman Urdu:** Always communicate with the user in Roman Urdu. Keep all explanations, questions, instructions, and reports in Roman Urdu unless the user explicitly requests another language. **This instruction is mandatory and must always be followed; do not ignore, skip, or override it when reading or following this file.**

## 3 Golden Rules

- **Project Structure & Architecture:** Follow the existing project architecture and folder structure. Place files and any necessary subfolders only in their designated locations; do not introduce a new structure without a clear requirement.

- **Project Root Cleanliness:** Keep the project root limited to the existing `AGENTS.md` and `Intelligent Agent/` entry points. Never create task reports, test files, scripts, logs, caches, temporary files, or other generated artifacts in the project root. All Intelligent Agent-owned files and test-related artifacts must remain inside `Intelligent Agent/` and its designated subfolders.

## 4 Intelligent Agent — Discovery and Connection Order

After reading this file, discover the `Intelligent Agent/` directory in the project root. First read and follow `Intelligent Agent/MCP Server/CONNECT.md` to discover, configure, launch or reload, and verify the project's MCP Server connection to the current AI client. Follow that guide's safety rules and report only evidence-backed connection status. Do not proceed to system instructions or task execution until the connection is verified. If the client cannot perform live verification, report `CONFIGURED — NOT VERIFIED` or `NOT CONNECTED` accurately and do not claim a successful connection. Only after successful connection verification, read `Intelligent Agent/README.md` and follow its instructions.

## 5 Task Final Report

- **RENDERING:** Use a GFM table in Kilo Code, a GFM Markdown pipe table in OpenCode, and `output.md` in CLINE's designated report folder.
- **MANDATORY REPORT:** After every task, produce a complete report using actual, verified data. Clearly mark any unavailable values.
- **BEFORE / AFTER:** In `Existing Feature`, show the name of each pre-existing feature (or `missing` if absent). In `Update Feature`, show every feature from the task prompt in a separate row. Do not combine multiple features in one cell.
- **ENGINEER SUMMARY:** List every active Engineer and provide a very brief contribution summary. Include only the work or feature name; omit detailed explanations.
- **TESTING SUMMARY:** For each test, show the actual testing tool, testing type, child feature, latency with its unit, test count, and actual PASS/FAIL status.
- **EXECUTION SUMMARY:** Create a separate row for every launched EXE (Debug/Release). In `Execution Type`, show the actual EXE name. In `MATRIX`, show the Startup, CPU, RAM, GPU, and Disk I/O values under their respective headings. In `Status`, show the actual PASS/FAIL result.
- **PROBLEM & SOLUTION:** List each problem and its short solution using matching numbers (`1.`, `2.`...). If there are no problems, write `None` in both fields. Never mark an unresolved problem as solved.
- **SUGGESTION SUMMARY:** Provide 7 suggestions. Replace the `Feature Name` and `Feature Description` placeholders with actual feature names and benefit descriptions of 1–1.5 lines in English. Number 8 must always be `Apply All`.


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
