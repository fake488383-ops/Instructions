# Required Task Workflow

## 1. Activate all 25 Engineers
For every user task, the Intelligent Engine sends task context to all 25 canonical Engineers. Every Engineer returns an assessment in fixed role order, including a reasoned NO_CHANGE where appropriate. No role is silently skipped.

## 2. Coordinate and plan together
The Engine consolidates assessments into one shared plan with domain ownership, interfaces, risks, dependencies, and acceptance criteria. Architecture Engineer publishes project structure, file/folder placement, naming, and component boundaries early. UI-UX and all other Engineers contribute specialist decisions and coordinate interfaces through the shared coordination channel.

## 3. Execute in parallel where safe
Independent work items execute concurrently. Only real dependencies or shared-file conflicts create a wait. The Engine tracks activation, work-item status, dependencies, progress events, evidence, retries, and blockers throughout execution. Each Engineer owns its domain and coordinates before changing another Engineer's owned files or a shared interface.

## 4. Run final QA in strict order
After all non-QA work is complete or explicitly classified with evidence:
1. QA Automation Engineer runs automated tests and reports evidence.
2. QA Testing Engineer runs last and performs actual application launch and manual/UI verification where applicable.

A failed or blocked QA stage prevents PASS. Do not claim GUI verification when the required desktop environment is unavailable.

## 5. Final report handoff
The Intelligent Engine consolidates all 25 assessments, execution outcomes, monitoring/coordination events, evidence references, and both QA reports into a structured final task result. It returns that result to the connected IDE AI Agent and directs the Agent to generate and present the user-facing task report. The Agent reports changed files, checks, evidence, blockers, and truthful final status; it must not invent results.

## Required sequence
All 25 Engineers activate and assess -> shared plan -> continuous coordination and monitoring -> dependency-aware parallel execution -> QA Automation Engineer -> QA Testing Engineer -> Intelligent Engine final result -> IDE AI Agent generates the user-facing report.

Parallel execution is required for independent work, not conflicting edits or tasks whose inputs are not ready. If the connected gateway cannot perform concurrent calls, report the limitation honestly; do not label sequential execution as parallel.
