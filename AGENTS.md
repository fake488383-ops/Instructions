# Enterprise Level Software Engineering AI Instruction

## 1 Overview

Use Qt 6 with Qt WebEngine for the frontend (HTML, CSS, JavaScript/TypeScript) and C++ for the application backend. Use Python only for AI/agent intelligence and framework automation. Keep components modular with explicit interfaces; use Qt WebChannel when JavaScript-to-C++ communication is needed. Additional frontend technologies are allowed, but do not use QML, Qt Quick, or Qt Widgets.

## 2 First Priority

- **Language:** Always communicate with the user in natural, simple Roman Urdu. Keep technical terms, code, commands, file names, and proper nouns unchanged. Never use Urdu or Hindi/Devanagari script unless requested.

## 3 Golden Rules

- **Project Structure & Architecture:** Follow the existing project architecture and folder structure. Place files and any necessary subfolders only in their designated locations; do not introduce a new structure without a clear requirement.

- **Project Root Cleanliness:** Keep the entire project root clean. Do not create extra files or folders directly in the root. Keep all project work within the existing designated locations and create only root-level items explicitly required by the established project structure.

## 4 Intelligent System — Discovery Direction

After reading this file, discover the `Intelligent System/` directory in the project root, read `Intelligent System/README.md`, and follow its authoritative documentation map and workflow.

## 5 Task Final Report

- **MANDATORY TERMINAL REPORT:** Whenever the AI Agent finishes, pauses, exits, is blocked, fails, or otherwise stops work on an accepted task, it must first invoke the Intelligent System MCP tool `generate_task_final_report` with the actual task evidence and terminal status. A report is required for PASS, FAIL, BLOCKED, PARTIAL, CANCELLED, and interrupted work; stopping must never silently omit the report.
- **REPORT OWNERSHIP:** Intelligent System owns report generation and the canonical Task Final Report Table. The IDE AI Agent supplies verified task evidence and invokes the reporting tool; it must not invent, replace, shorten, or independently render a competing final-report format.
- **NO FALSE COMPLETION:** The report must distinguish completed, pending, failed, blocked, not applicable, and unverified work. A stopped task is not automatically successful. Missing evidence must be shown as `N/A`, `Pending`, or `Not Verified`, never fabricated.
- **REPORT STORAGE:** Persist generated reports only inside `Intelligent System/Intelligent Engine/Runtime/Reports/`. Never create report files, temporary scripts, logs, or generated artifacts in the project root.
- **STOP/CRASH LIMITATION:** The Agent must invoke the report tool before a controlled stop. If the host process is forcibly terminated or crashes before the invocation, the MCP framework cannot guarantee a report unless the host provides a termination callback/recovery event; record this as an explicit limitation rather than claiming automatic generation.
- **DYNAMIC TABLES:** All report tables expand horizontally in real time. Show each new feature/item in its own next column; add columns as needed. Do not use fixed feature columns, rows, or static values.
- **BEFORE:** Show the feature name if it exists; otherwise, show `Missing`.
- **AFTER:** Show only the name of each feature newly added and integrated into the project.
- **ENGINEER SUMMARY:** In `Engineer Title`, use the exact Engineer name/title listed in `Intelligent System/Engineer Team/` for each Engineer who actually worked on the task. Include no other or invented Engineer names. In `Short Contribution`, briefly describe that Engineer's actual contribution.
- **TESTING SUMMARY:** Show the actual tool names used, testing types (e.g. Unit, Integration, End-to-End), tested child-feature names, measured performance (ms/seconds/minutes), test count, and `PASS`/`FAIL`.
- **EXECUTION SUMMARY:** Show only actual build output EXE files that were successfully built and launched; do not list source files, project files, or unlaunched artifacts. Add one row per launched EXE with its exact Debug/Release mode and EXE name, real-time measured startup time, CPU, RAM, GPU, and Disk I/O, plus `PASS`/`FAIL`. Use `N/A` for any metric that cannot be measured; never estimate or invent values.
- **PROBLEM & SOLUTION:** Update in real time while the Agent works. Add each actual problem briefly in the `Problem` column and its matching solution in the same row of the `Solution` column. List each new problem on the next row in occurrence order. Use `Pending` until resolved, then record the actual solution. Write `None` if no problems occur.
- **SUGGESTION SUMMARY:** Generate exactly 7 project-relevant feature suggestions in the final report, based on the project's current state. Use one table column with 7 numbered rows; each row shows the feature title and a short description of its expected benefit. Show the 8th row as `Apply All`; apply all seven suggestions only after user approval.
- **COMPLETION:** When the Agent finishes the task, generate the final report table. Then close other running project EXEs, launch the successfully built Release EXE, and leave it running.


- **DYNAMIC TABLES:** All report tables expand horizontally in real time. Show each new feature/item in its own next column; add columns as needed. Do not use fixed feature columns, rows, or static values.
- **BEFORE:** Show the feature name if it exists; otherwise, show `Missing`.
- **AFTER:** Show only the name of each feature newly added and integrated into the project.
- **ENGINEER SUMMARY:** In `Engineer Title`, use the exact Engineer name/title listed in `Intelligent System/Engineer Team/` for each Engineer who actually worked on the task. Include no other or invented Engineer names. In `Short Contribution`, briefly describe that Engineer's actual contribution.
- **TESTING SUMMARY:** Show the actual tool names used, testing types (e.g. Unit, Integration, End-to-End), tested child-feature names, measured performance (ms/seconds/minutes), test count, and `PASS`/`FAIL`.
- **EXECUTION SUMMARY:** Show only actual build output EXE files that were successfully built and launched; do not list source files, project files, or unlaunched artifacts. Add one row per launched EXE with its exact Debug/Release mode and EXE name, real-time measured startup time, CPU, RAM, GPU, and Disk I/O, plus `PASS`/`FAIL`. Use `N/A` for any metric that cannot be measured; never estimate or invent values.
- **PROBLEM & SOLUTION:** Update in real time while the Agent works. Add each actual problem briefly in the `Problem` column and its matching solution in the same row of the `Solution` column. List each new problem on the next row in occurrence order. Use `Pending` until resolved, then record the actual solution. Write `None` if no problems occur.
- **SUGGESTION SUMMARY:** Generate exactly 7 project-relevant feature suggestions in the final report, based on the project's current state. Use one table column with 7 numbered rows; each row shows the feature title and a short description of its expected benefit. Show the 8th row as `Apply All`; apply all seven suggestions only after user approval.
- **COMPLETION:** When the Agent finishes the task, generate the final report table. Then close other running project EXEs, launch the successfully built Release EXE, and leave it running.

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
