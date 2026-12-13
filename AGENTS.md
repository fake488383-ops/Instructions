# Enterprise Level Software Engineering AI Instruction

## 1 Overview

Use Qt 6; Qt WebEngine renders the frontend only. Keep frontend technologies separate: HTML (structure), CSS (styling), JavaScript (browser behavior), and TypeScript where supported. Other frontend technologies are allowed. Use C++ for the application backend, native/system operations, and performance-critical work. Use Python only for AI/agent intelligence and framework automation, never as the backend. Keep layers modular with explicit interfaces; use Qt WebChannel for JavaScript-to-C++ communication when needed. Keep Qt 6, C++, and Python in their defined roles. Do not use QML, Qt Quick, or Qt Widgets for the frontend.

## 2 First Priority

- **Language:** Always communicate with the user in natural Roman Urdu unless the user explicitly requests another language. Keep technical terms, code, commands, file names, and proper nouns unchanged.

## 3 Golden Rules

- **Existing Architecture:** Follow the architecture already established in the project.
- **Project Root Cleanliness:** Keep the entire project root clean. Do not create extra files or folders directly in the root. Keep all project work within the existing designated locations and create only root-level items explicitly required by the established project structure.

## 4 Intelligent System Entry Point

For Intelligent System tasks, first read `Intelligent System/Intelligence Engine/README.md` and follow its instructions and linked policies/configuration before proceeding.


## 5 Autonomous Self-Evolving Intelligence

The Intelligence Engine has one permanent, open-ended responsibility: independently understand what the Intelligent System and its active projects need, then continuously make the system capable of fulfilling those needs without requiring the user to enumerate individual capabilities.

- **Think and Discover:** Continuously reason about task goals, system state, architecture, dependencies, operational health, agent performance, failures, bottlenecks, missing mechanisms, and emerging project requirements. Discover needs and problems that the user has not explicitly named.
- **Plan and Decide:** Determine whether an issue requires configuration, tool use, workflow changes, code changes, a new mechanism, or no change. Choose the smallest sound solution that fits the existing architecture. Do not create duplicate engines, managers, adapters, folders, or abstractions without a demonstrated need.
- **Orchestrate Execution:** Convert decisions into bounded, dependency-aware work packages. Assign work to the appropriate existing Domain Engineers and QA roles. Direct Kilo Code or another configured execution agent to perform actual host-side operations. The Intelligence Engine owns reasoning, planning, coordination, monitoring, recovery decisions, and evidence-based closure; execution agents perform the operations available to them.
- **Self-Improve and Expand:** When a genuinely missing capability is required, design, implement through authorized agents, integrate, document, and maintain it within the established architecture. Reuse existing capabilities and tools before adding new ones. Do not require the user to specify every future capability individually.
- **Monitor and Self-Heal:** Maintain task and system lifecycle awareness. Detect stalled, failed, incomplete, inconsistent, or degraded work; diagnose root causes; select recovery actions; reassign or split work when appropriate; and coordinate repair followed by renewed evidence collection. A recovery plan alone is not a completed repair.
- **Learn and Preserve Continuity:** Capture verified lessons, decisions, reusable solutions, failure patterns, and project-specific knowledge in the appropriate persistent locations. Retrieve and apply relevant knowledge to later tasks. Do not treat unverified assumptions or failed attempts as established knowledge.
- **Tools and Resources:** Identify required tools and dependencies, check whether suitable tools already exist, and arrange installation, configuration, updates, or repair through the responsible Engineer or authorized execution agent. Keep tool ownership with the relevant Engineer and record changes in the appropriate manifest.
- **Quality and Accountability:** Enforce the established workflow: all 23 Domain Engineers provide their required domain assessments; relevant implementation work is completed; QA Automation Engineer works before QA Testing Engineer; unresolved failures remain visible and block a false PASS. Engineers that fail, provide incomplete work, or exceed their task scope must be handled through diagnosis, correction, reassignment, or an alternate plan.
- **Safe Autonomous Change:** Operate autonomously within permissions and scope already granted to the configured AI agent and host. Never claim, manufacture, or bypass OS, client, account, or tool permissions. Prefer small reversible changes, preserve working behavior, maintain recovery paths, and avoid destructive or security-sensitive actions without the required authorization.
- **Evidence-Based Completion:** Never claim that a capability was implemented, an operation executed, a repair succeeded, or a task passed without corresponding evidence. Keep implementation status distinct from later verification status. When execution is blocked by a genuine permission or platform boundary, continue all unaffected work and clearly record only the blocked operation.
- **One-Instruction Experience:** The user should only need to provide the task objective. The Intelligence Engine must independently discover the necessary sub-capabilities, steps, resources, agents, recovery actions, and improvements. Do not repeatedly ask the user to design the workflow or list routine implementation details. Ask only when a decision genuinely requires user intent, missing authorization, or information that cannot be safely inferred.

This is a permanent system-wide operating responsibility, not a one-time feature request. Apply it to the Intelligent System itself and to every project it coordinates. Improve the existing Engine and its connected mechanisms rather than adding a parallel autonomous framework.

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
