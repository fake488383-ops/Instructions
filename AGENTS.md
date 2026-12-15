# Enterprise Level Software Engineering AI Instruction

## 1 Overview

This project is an AI-agent-driven software engineering framework. Use Qt 6 with Qt WebEngine for the frontend (HTML, CSS, JavaScript/TypeScript) and C++ for the application backend; use Python only for AI/agent intelligence and framework automation. Keep components modular with clear interfaces, and use Qt WebChannel when JavaScript-to-C++ communication is required. Do not use QML, Qt Quick, or Qt Widgets. This file is the entry point; `Intelligent System/README.md` is the authoritative guide for system architecture, Engineer responsibilities, autonomous execution, recovery, and QA.

## 2 First Priority

- **Roman Urdu:** Always communicate with the user in Roman Urdu. Keep all explanations, questions, instructions, and reports in Roman Urdu unless the user explicitly requests another language.

## 3 Golden Rules

- **Project Structure & Architecture:** Follow the existing project architecture and folder structure. Place files and any necessary subfolders only in their designated locations; do not introduce a new structure without a clear requirement.

- **Project Root Cleanliness:** Keep the project root limited to the existing `AGENTS.md` and `Intelligent Agent/` entry points. Never create task reports, test files, scripts, logs, caches, temporary files, or other generated artifacts in the project root. All Intelligent Agent-owned files and test-related artifacts must remain inside `Intelligent Agent/` and its designated subfolders.

## 4 Intelligent Agent — Discovery Direction

After reading this file, discover the `Intelligent Agent/` directory in the project root and read `Intelligent Agent/README.md`. Follow its authoritative documentation map and workflow. The `Intelligent Engine/` is the central coordination engine, and the `MCP Server/` provides the connection and authorized tool access for the connected AI Agent. Use their respective documentation as directed by `Intelligent Agent/README.md`.

## 5 Task Final Report

- **COMPLETION:** After every task segment, pause, stop, or yield, render the `Task Final Report` Markdown table directly in the connected AI Agent's CLI/conversation output. This is display-only: do not create, save, or update any `.md`, `.txt`, `.json`, or other report file unless the user explicitly requests a file. Include actual changes, Engineer contributions, testing/execution results, and problem resolutions. Use verified evidence only; never invent `PASS`.
- **DYNAMIC TABLES:** All report tables expand horizontally in real time. Show each new feature/item in its own next column; add columns as needed. Do not use fixed feature columns, rows, or static values.
- **BEFORE:** Show the feature name if it exists; otherwise, show `Missing`.
- **AFTER:** Show only the name of each feature newly added and integrated into the project.
- **ENGINEER SUMMARY:** In `Engineer Title`, use the exact Engineer name/title listed in `Intelligent System/Engineer Team/` for each Engineer who actually worked on the task. Include no other or invented Engineer names. In `Short Contribution`, briefly describe that Engineer's actual contribution.
- **TESTING SUMMARY:** Show the actual tool names used, testing types (e.g. Unit, Integration, End-to-End), tested child-feature names, measured performance (ms/seconds/minutes), test count, and `PASS`/`FAIL`.
- **EXECUTION SUMMARY:** Show only actual build output EXE files that were successfully built and launched; do not list source files, project files, or unlaunched artifacts. Add one row per launched EXE with its exact Debug/Release mode and EXE name, real-time measured startup time, CPU, RAM, GPU, and Disk I/O, plus `PASS`/`FAIL`. Use `N/A` for any metric that cannot be measured; never estimate or invent values.
- **PROBLEM & SOLUTION:** Update in real time while the Agent works. Add each actual problem briefly in the `Problem` column and its matching solution in the same row of the `Solution` column. List each new problem on the next row in occurrence order. Use `Pending` until resolved, then record the actual solution. Write `None` if no problems occur.
- **SUGGESTION SUMMARY:** Generate exactly 7 project-relevant feature suggestions in the final report, based on the project's current state. Use one table column with 7 numbered rows; each row shows the feature title and a short description of its expected benefit. Show the 8th row as `Apply All`; apply all seven suggestions only after user approval.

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
    <tr><td colspan="120" style="text-align:left;vertical-align:top">1. Feature Title — Short benefit description</td></tr>
    <tr><td colspan="120" style="text-align:center;vertical-align:middle;text-align:center !important" align="center">Apply All</td></tr>
  </tbody>
</table>
