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
- **Intelligent System Framework:** This `AGENTS.md` remains the original primary entry point. For the current development workflow, Engineers, Governance, agent adapters, MCP, implementation, testing, verification, recovery and reporting, read and follow `Intelligent System/AGENT_ROADMAP_AUTOMATION.md` and `Intelligent System/DEVELOPMENT_RULES.md`. Keep all detailed development-framework instructions and components inside `Intelligent System/`. These documents provide the current framework procedures; do not replace, shorten, rewrite or remove any existing instruction in this file.


## 4 Automatic Roadmap Execution

- Jab AI Agent `AGENTS.md` follow kare, to woh automatically `Intelligent System/AGENT_ROADMAP_AUTOMATION.md` ko bhi follow kare aur us mein defined tamam automation, setup, connections aur execution steps khud perform kare. Routine setup ke liye user se dobara instructions na maange; sirf required permission ya credentials maange.

## 7 Task Final Report

- **TASK FINAL REPORT:** Har task complete karne ke foran baad Task Final Report lazmi generate karo. Report real task activity se dynamically banao; rows, Engineers, features, tests ya metrics ki koi fixed tadaad nahi. Sirf actual verified work aur evidence dikhao. Har entry short title/value mein ho; lambi descriptions na likho. Jo section ya result apply nahi hota, usay invent na karo.
- **OPENCODE REPORT RENDERER:** Active agent ka supported native Markdown/table renderer use karo. OpenCode ke liye GitHub-Flavored Markdown (GFM) use karo; raw HTML/markup output na karo.
- **CLINE REPORT RENDERER:** Cline must render every Task Final Report using this template as an ASCII table, not raw markup.
- **BEFORE / AFTER:** `BEFORE` mein sirf woh feature title ho jo task se pehle project mein maujood tha. `AFTER` mein woh feature title ho jis par agent ne actual kaam karke add/update kiya. Naya feature ho to `BEFORE: Missing`. Sirf short feature titles; koi description nahi.
- **ENGINEER SUMMARY:** Sirf woh Engineers dikhao jinhon ne waqai task par kaam kiya. 3-column horizontal layout rakho aur zaroorat par rows barhao. Har cell mein exact Engineer title aur neeche us feature/work ka bohat short contribution ho. Koi extra description ya inactive Engineer nahi.
- **TESTING SUMMARY:** Sirf waqai run kiye gaye tests dikhao. Column order: `TESTING TYPE` (test method/type), `TESTING TOOL` (actual tool ka exact naam), `TESTING FEATURE` (main feature ke andar tested child-feature title, jaise STT/TTS/microphone), `MATRIX` (short measured metric, jaise response time/latency in ms), `TEST` (actual numeric test count), `STATUS` (`PASS`/`FAIL`). Tool ya metric guess na karo. Pehle se maujood test/result ko evidence ke mutabiq rehne do; jo test nahi hua usay performed na dikhao.
- **EXECUTION SUMMARY:** Sirf actual Debug/Release build ke EXE launch/runtime results dikhao. `EXECUTION` mein build/configuration aur EXE title ho. `MATRIX` mein measured start time, CPU %, GPU %, RAM MB aur zaroori runtime metrics short units ke sath hon. `STATUS` sirf evidence-backed `PASS`/`FAIL` ho. Build ya launch na hua ho to successful execution claim na karo.
- **PROBLEM AND SOLUTION:** Kaam ke dauran aane wali har actual problem aur uska matching solution side-by-side likho; dono short hon. Unresolved problem ko clearly mark karo. Koi problem na ho to `None` likho.
- **SUGGESTION SUMMARY:** Har suggestion mein sirf short `FEATURE TITLE` aur neeche ek short line ho ke feature add karne se kya faida hoga. Sirf relevant, evidence-based suggestions; fixed count nahi. Approval ke baghair implement na karo.

<table align="center" width="100%" bgcolor="#000000" style="width: 100%; table-layout: fixed; overflow-wrap: anywhere; white-space: normal;">
  <tr><th color="#FFFFFF" colspan="12" align="center" bgcolor="#000000">Task Final Report</th></tr>
  <tr><th color="#FFFFFF" align="center" colspan="6" width="50%" bgcolor="#000000">BEFORE</th><th color="#FFFFFF" align="center" colspan="6" width="50%" bgcolor="#000000">AFTER</th></tr>
  <tr><td color="#FFFFFF" align="center" colspan="6" width="50%">[Existing Feature Title / Missing]</td><td color="#FFFFFF" align="center" colspan="6" width="50%">[Added / Updated Feature Title]</td></tr>
  <tr><th color="#FFFFFF" colspan="12" align="center" bgcolor="#000000">ENGINEER SUMMARY</th></tr>
  <tr>
    <td color="#FFFFFF" align="center" colspan="4">[Engineer Title]<br>[Short Contribution]</td>
    <td color="#FFFFFF" align="center" colspan="4">[Engineer Title]<br>[Short Contribution]</td>
    <td color="#FFFFFF" align="center" colspan="4">[Engineer Title]<br>[Short Contribution]</td>
  </tr>
  <tr><th color="#FFFFFF" colspan="12" align="center" bgcolor="#000000">TESTING SUMMARY</th></tr>
  <tr><th color="#FFFFFF" align="center" colspan="2" bgcolor="#000000">TESTING TYPE</th><th color="#FFFFFF" align="center" colspan="2" bgcolor="#000000">TESTING TOOL</th><th color="#FFFFFF" align="center" colspan="2" bgcolor="#000000">TESTING FEATURE</th><th color="#FFFFFF" align="center" colspan="2" bgcolor="#000000">MATRIX</th><th color="#FFFFFF" align="center" colspan="2" bgcolor="#000000">TEST</th><th color="#FFFFFF" align="center" colspan="2" bgcolor="#000000">STATUS</th></tr>
  <tr><td color="#FFFFFF" align="center" colspan="2">[Type]</td><td color="#FFFFFF" align="center" colspan="2">[Tool Name]</td><td color="#FFFFFF" align="center" colspan="2">[Child Feature]</td><td color="#FFFFFF" align="center" colspan="2">[Metric + Unit]</td><td color="#FFFFFF" align="center" colspan="2">[Count]</td><td color="#FFFFFF" align="center" colspan="2">[PASS / FAIL]</td></tr>
  <tr><th color="#FFFFFF" colspan="12" align="center" bgcolor="#000000">EXECUTION SUMMARY</th></tr>
  <tr><th color="#FFFFFF" align="center" colspan="4" bgcolor="#000000">EXECUTION</th><th color="#FFFFFF" align="center" colspan="4" bgcolor="#000000">MATRIX</th><th color="#FFFFFF" align="center" colspan="4" bgcolor="#000000">STATUS</th></tr>
  <tr><td color="#FFFFFF" align="center" colspan="4">[Debug / Release EXE]</td><td color="#FFFFFF" align="center" colspan="4">[Start: s | CPU: % | GPU: % | RAM: MB]</td><td color="#FFFFFF" align="center" colspan="4">[PASS / FAIL]</td></tr>
  <tr><th color="#FFFFFF" colspan="12" align="center" bgcolor="#000000">PROBLEM AND SOLUTION</th></tr>
  <tr><th color="#FFFFFF" align="center" colspan="6" bgcolor="#000000">PROBLEM</th><th color="#FFFFFF" align="center" colspan="6" bgcolor="#000000">SOLUTION</th></tr>
  <tr><td color="#FFFFFF" align="center" valign="top" colspan="6">[Short Problem / None]</td><td color="#FFFFFF" align="center" valign="top" colspan="6">[Short Solution / Unresolved]</td></tr>
  <tr><th color="#FFFFFF" colspan="12" align="center" bgcolor="#000000">SUGGESTION SUMMARY</th></tr>
  <tr><td color="#FFFFFF" align="left" colspan="12"><strong>[FEATURE TITLE]</strong><br>[Short benefit of adding this feature]</td></tr>
</table>
## 8 Project Health Report

- On every task, Governance performs a lightweight, task-relevant health and self-improvement scan as part of its automatic lifecycle. Run the full project-wide 14-Engineer health audit only when the user requests it, on a configured scheduled audit, or when a serious cross-project failure/risk justifies it. Do not burden ordinary tasks with an unrelated full-project audit.

- **TABLE DIMENSIONS:** Keep the Project Health Report table at the available report width with fixed column proportions. Wrap cell content and allow rows to grow vertically; preserve all columns, findings and evidence.
- **Governance-Owned Engineer Selection:** The user never selects or manually activates Engineers. Governance evaluates all 14 canonical capability profiles against the actual task, project context, dependencies and risk, then independently selects and activates only relevant Engineers through real provider sessions. Non-selected Engineers remain inactive during routine tasks; full-team 14-session activation is reserved for a full-team audit or explicit readiness check.
- **Full-Team Audit:** A separate project-wide audit runs only when the user explicitly requests it or an approved schedule/serious cross-project risk triggers it. It must not be confused with the normal per-task role-assessment wave.
- **Audit Scope:** Inspect existing and missing features, issues, bugs, risks, useless/redundant parts, and improvement opportunities. Check project code, requirements, architecture, dependencies, integrations, compatibility, quality, maintenance, and runtime behavior. Compare relevant findings with reliable, current external documentation or standards when useful.
- **Continuous Discovery:** Append each newly verified finding and keep IDs/counts current. Report the actual evidence-backed findings; do not impose a minimum or continue indefinitely. Set audit depth to scope, risk, available time, and resources, and stop when the agreed scope is adequately covered or a genuine limit is reached. Never fabricate or duplicate findings.
- **Finding Fields:** OBSERVED STATE contains the actual `FINDING TITLE` and short `ISSUE DESCRIPTION`. TARGET STATE contains the recommended `IMPROVEMENT TITLE` and short `IMPROVEMENT DESCRIPTION`. Write descriptions in simple Roman Urdu; keep titles concise and columns equal-width.
- **Status:** Show the current evidence-backed classification, such as `BUG`, `FIX REQUIRED`, `MISSING`, `IMPROVEMENT`, `USELESS`, or `RISK`; update it when verification changes. Do not mark a recommendation as implemented.
- **Evidence & Quality:** Verify each finding against project evidence; omit clean areas and merge duplicates. Clearly disclose uninspected or blocked scope.
- **Finding Selection & Apply:** Give every finding a unique sequential ID. Audit remains read-only; apply only IDs selected by the user, then verify each applied change.
- **Report:** Keep the full-width `Project Health Report` title above ID, OBSERVED STATE, TARGET STATE, and STATUS. Keep the table width and column proportions fixed; wrap long content and allow height to grow vertically. Do not resize columns dynamically to fit content.

<table align="center" width="100%" style="width: 100%; table-layout: fixed; overflow-wrap: anywhere; white-space: normal;">
  <tr><th align="center" colspan="4">Project Health Report</th></tr>
  <tr><th align="center">ID</th><th align="center">OBSERVED STATE</th><th align="center">TARGET STATE</th><th align="center">STATUS</th></tr>
  <tr><td>[ID]</td><td><strong>FINDING TITLE</strong><br><strong>ISSUE DESCRIPTION</strong></td><td><strong>IMPROVEMENT TITLE</strong><br><strong>IMPROVEMENT DESCRIPTION</strong></td><td>[Real-Time Status]</td></tr>
</table>
