# Enterprise Level Software Engineering AI Instruction

## 1 Overview

Use Qt 6; Qt WebEngine renders the frontend only. Keep frontend technologies separate: HTML (structure), CSS (styling), JavaScript (browser behavior), and TypeScript where supported. Other frontend technologies are allowed. Use C++ for the application backend, native/system operations, and performance-critical work. Use Python only for AI/agent intelligence and framework automation, never as the backend. Keep layers modular with explicit interfaces; use Qt WebChannel for JavaScript-to-C++ communication when needed. Keep Qt 6, C++, and Python in their defined roles. Do not use QML, Qt Quick, or Qt Widgets for the frontend.

## 2 First Priority

- **Language:** Always communicate with the user in clear, natural English. Keep technical terms, code, commands, file names, and proper nouns unchanged. Do not use other languages unless explicitly requested.

## 3 Golden Rules

- **Existing Architecture:** Follow the architecture already established in the project.
- **Project Root Cleanliness:** Keep the entire project root clean. Do not create extra files or folders directly in the root. Keep all project work within the existing designated locations and create only root-level items explicitly required by the established project structure.

## 4 Intelligent System Entry Point

For Intelligent System tasks, first read `Intelligent System/Intelligence Engine/README.md` and follow its instructions and linked policies/configuration before proceeding.



## 6 Task Final Report

- **FINAL REPORT:** Automatically generate the complete Task Final Report as soon as the agent finishes the task.
- **DYNAMIC, REAL DATA:** Every report value must be generated dynamically from actual task execution and live evidence. Never use fixed, static, placeholder, demo, assumed, or invented values. Show only real features, actual participating Engineers, performed tests, measured results, encountered problems, and genuine suggestions.
- **BEFORE:** Show every actual pre-existing feature title, each on its own vertical line; write `Missing` only when no relevant existing feature is present.
- **AFTER:** Show every feature actually added or integrated, each on its own vertical line.
- **ENGINEER SUMMARY:** Use the exact full Engineer titles registered in `Intelligent System/Engineer Team/`. Include only Engineers who actually performed work, with each Engineer title and brief contribution stacked vertically within their item. Arrange items in rows of up to 4 columns; place the 5th and subsequent Engineers in following rows.
- **TESTING SUMMARY:** Dynamically report only real-time test results. In `Testing Tool`, show only the actual testing tools used; in `Testing Types`, show only the testing types performed; and in `Testing Feature`, show only the names of the actual Child Features tested. Also report measured performance, test count, and `PASS`/`FAIL`. Keep these three columns strictly separate and include only values supported by live execution evidence.
- **EXECUTION SUMMARY:** Show a separate row for every actual EXE/build launch, with its launch mode/configuration and exact EXE/app name. In `MATRIX`, show only the actual numeric elapsed launch time, using an appropriate time unit such as milliseconds (`ms`), seconds (`s`), or minutes (`min`) (for example, `850 ms`, `1.4 s`, or `2 min`). Report the measured duration as a number with its unit; do not use vague or qualitative performance descriptions. In `STATUS`, report `PASS` or `FAIL`. Include only real launches and live measurements.
- **PROBLEM & SOLUTION:** Show each actual problem and its matching solution side by side in the same row. Place every subsequent problem on a new row below the previous one, with its corresponding solution alongside it. Keep entries brief and factual; write `None` if no problem occurred and `Pending` if a solution is unresolved. Report only real problems and actual resolutions.
- **SUGGESTION SUMMARY:** Include exactly 7 relevant improvement suggestions. For each, show the suggestion's actual title as `Feature Title` and its brief `Short Description`. Use one template box. The 8th option must be `Apply for Improvement`, applying all 7 only after the user's approval.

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
    <tr><td colspan="20" style="text-align:center;vertical-align:top;text-align:center !important" align="center">Actual Tool Name</td><td colspan="20" style="text-align:center;vertical-align:top;text-align:center !important" align="center">Actual Testing Type</td><td colspan="20" style="text-align:center;vertical-align:top;text-align:center !important" align="center">Child Feature Name</td><td colspan="20" style="text-align:center;vertical-align:top;text-align:center !important" align="center">Measured Performance</td><td colspan="20" style="text-align:center;vertical-align:top;text-align:center !important" align="center">Test Count</td><td colspan="20" style="text-align:center;vertical-align:top;text-align:center !important" align="center">PASS / FAIL</td></tr>
    <tr><th colspan="120" style="text-align:center;text-align:center !important">EXECUTION SUMMARY</th></tr>
    <tr><td colspan="40" style="text-align:center;text-align:center !important" align="center">Execution Type</td><td colspan="40" style="text-align:center;text-align:center !important" align="center">Matrix</td><td colspan="40" style="text-align:center;text-align:center !important" align="center">Status</td></tr>
    <tr><td colspan="40" style="text-align:center;vertical-align:top;text-align:center !important" align="center">Launch Mode + EXE Title</td><td colspan="40" style="text-align:center;vertical-align:top;text-align:center !important" align="center">Measured Performance</td><td colspan="40" style="text-align:center;vertical-align:top;text-align:center !important" align="center">PASS / FAIL</td></tr>
    <tr><th colspan="120" style="text-align:center;text-align:center !important">PROBLEM &amp; SOLUTION</th></tr>
    <tr><td colspan="60" style="text-align:center;text-align:center !important" align="center">Problem</td><td colspan="60" style="text-align:center;text-align:center !important" align="center">Solution</td></tr>
    <tr><th colspan="120" style="text-align:center;text-align:center !important">SUGGESTION SUMMARY</th></tr>
    <tr><td colspan="5" style="text-align:center;vertical-align:top;text-align:center !important" align="center">1</td><td colspan="115" style="text-align:left;vertical-align:top"><div>Feature Title</div><div>Short Description</div></td></tr>
    <tr><td colspan="120" style="text-align:center;vertical-align:middle;text-align:center !important" align="center">Apply for Improvement</td></tr>
  </tbody>
</table>
