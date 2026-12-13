# Enterprise Level Software Engineering AI Instruction

## 1 Overview

Use Qt 6; Qt WebEngine renders the frontend only. Keep frontend technologies separate: HTML (structure), CSS (styling), JavaScript (browser behavior), and TypeScript where supported. Other frontend technologies are allowed. Use C++ for the application backend, native/system operations, and performance-critical work. Use Python only for AI/agent intelligence and framework automation, never as the backend. Keep layers modular with explicit interfaces; use Qt WebChannel for JavaScript-to-C++ communication when needed. Keep Qt 6, C++, and Python in their defined roles. Do not use QML, Qt Quick, or Qt Widgets for the frontend.

## 2 First Priority

- **Language:** Always communicate with the user in clear, natural English. Keep technical terms, code, commands, file names, and proper nouns unchanged. Do not use other languages unless explicitly requested.

## 3 Golden Rules

- **Existing Architecture:** Follow the architecture already established in the project.
- **Project Root Cleanliness:** Keep the entire project root clean. Do not create extra files or folders directly in the root. Keep all project work within the existing designated locations and create only root-level items explicitly required by the established project structure.

## 3A Intelligent System Entry Point

For Intelligent System tasks, first read `Intelligent System/Intelligence Engine/README.md` and follow its instructions and linked policies/configuration before proceeding.

## 5 Task Final Report

- **BEFORE:** Show only the title of the feature that existed before the task; write `Missing` if no existing feature is present.
- **AFTER:** Show only the title of the feature being added or integrated.
- **ENGINEER SUMMARY:** Use the exact full Engineer titles registered in `Intelligent System/Engineer Team/`. Include only Engineers who actually performed work, and give each a brief, specific summary of what they worked on.
- **TESTING SUMMARY:** For every test actually performed, report the actual testing tool name, the testing type (e.g., Unit, Integration, or End-to-End), the exact child feature tested, its measured performance metrics (e.g., latency in `ms`), the test count, and the `PASS`/`FAIL` status. Use the child-feature titles belonging to the feature added or integrated; do not use only the parent feature title. Report real evidence and measured values from the connected AI Agent and Intelligent System only.
- **EXECUTION SUMMARY:** Show a separate row for every actual EXE/build launch. In `Execution Type`, specify the launch mode/configuration (Debug, Release, or another build) and the exact EXE/app title or name. In `MATRIX`, report that launch's measured startup time, CPU%, RAM (MB), GPU%, CPU cycles, and Disk I/O using concise units. In `STATUS`, report `PASS` or `FAIL` for that launch. Report only actual launches and measured values.
- **PROBLEM & SOLUTION:** List each actual problem encountered during the work in the `Problem` column, alongside its corresponding resolution in the `Solution` column. Keep both entries brief, clear, and factual. Write `None` if no problem occurred, and `Pending` if a resolution is still pending. Report only real problems and their actual resolutions.
- **SUGGESTION SUMMARY:** Include exactly 7 relevant improvement suggestions for the project in every report. Each suggestion must contain a `Feature Title` and a brief description of its benefit. Use only one template box. The 8th option must be `Apply for Improvement`, which applies all 7 suggestions only after the user's approval.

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
    <tr><td colspan="60" align="center" style="vertical-align:middle;text-align:center !important">Existing Feature Title / Missing</td><td colspan="60" align="center" style="vertical-align:middle;text-align:center !important">Added Feature Title</td></tr>
    <tr><th colspan="120" style="text-align:center;text-align:center !important">ENGINEER SUMMARY</th></tr>
    <tr><td colspan="30" style="text-align:center;vertical-align:top;text-align:center !important" align="center"><div>Full Engineer Title</div><div>Short Contribution</div></td><td colspan="30" style="text-align:center;vertical-align:top;text-align:center !important" align="center"><div>Full Engineer Title</div><div>Short Contribution</div></td><td colspan="30" style="text-align:center;vertical-align:top;text-align:center !important" align="center"><div>Full Engineer Title</div><div>Short Contribution</div></td><td colspan="30" style="text-align:center;vertical-align:top;text-align:center !important" align="center"><div>Full Engineer Title</div><div>Short Contribution</div></td></tr>
    <tr><th colspan="120" style="text-align:center;text-align:center !important">TESTING SUMMARY</th></tr>
    <tr><td colspan="20" style="text-align:center;text-align:center !important" align="center">Testing Tool</td><td colspan="20" style="text-align:center;text-align:center !important" align="center">Testing Types</td><td colspan="20" style="text-align:center;text-align:center !important" align="center">Testing Feature</td><td colspan="20" style="text-align:center;text-align:center !important" align="center">MATRIX</td><td colspan="20" style="text-align:center;text-align:center !important" align="center">TEST</td><td colspan="20" style="text-align:center;text-align:center !important" align="center">STATUS</td></tr>
    <tr><td colspan="20" style="text-align:center;vertical-align:top;text-align:center !important" align="center">Actual Tool Name</td><td colspan="20" style="text-align:center;vertical-align:top;text-align:center !important" align="center">Unit / Integration / End-to-End</td><td colspan="20" style="text-align:center;vertical-align:top;text-align:center !important" align="center">Child Feature Name</td><td colspan="20" style="text-align:center;vertical-align:top;text-align:center !important" align="center">Measured Performance (e.g., ms)</td><td colspan="20" style="text-align:center;vertical-align:top;text-align:center !important" align="center">Test Count</td><td colspan="20" style="text-align:center;vertical-align:top;text-align:center !important" align="center">PASS / FAIL</td></tr>
    <tr><th colspan="120" style="text-align:center;text-align:center !important">EXECUTION SUMMARY</th></tr>
    <tr><td colspan="40" style="text-align:center;text-align:center !important" align="center">Execution Type</td><td colspan="40" style="text-align:center;text-align:center !important" align="center">Matrix</td><td colspan="40" style="text-align:center;text-align:center !important" align="center">Status</td></tr>
    <tr><td colspan="40" style="text-align:center;vertical-align:top;text-align:center !important" align="center">Launch Mode + EXE Title</td><td colspan="40" style="text-align:center;vertical-align:top;text-align:center !important" align="center">Startup · CPU · RAM · GPU · Cycles · Disk I/O</td><td colspan="40" style="text-align:center;vertical-align:top;text-align:center !important" align="center">PASS / FAIL</td></tr>
    <tr><th colspan="120" style="text-align:center;text-align:center !important">PROBLEM &amp; SOLUTION</th></tr>
    <tr><td colspan="60" style="text-align:center;text-align:center !important" align="center">Problem</td><td colspan="60" style="text-align:center;text-align:center !important" align="center">Solution</td></tr>
    <tr><th colspan="120" style="text-align:center;text-align:center !important">SUGGESTION SUMMARY</th></tr>
    <tr><td colspan="5" style="text-align:center;vertical-align:top;text-align:center !important" align="center">1</td><td colspan="115" style="text-align:left;vertical-align:top"><div>Feature Title</div><div>Short Description</div></td></tr>
    <tr><td colspan="120" style="text-align:center;vertical-align:middle;text-align:center !important" align="center">Apply for Improvement</td></tr>
  </tbody>
</table>
