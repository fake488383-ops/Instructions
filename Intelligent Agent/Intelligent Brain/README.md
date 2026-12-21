# Intelligent Brain

Intelligent Brain is the single workflow controller inside Intelligent Agent. It coordinates exactly 25 Engineers and enforces evidence-backed gates. It does not implement domain work, override Engineer decisions, or impersonate the connected IDE AI Agent.

## Mandatory task workflow

1. Receive and persist the task.
2. Dispatch it to all 25 Engineers, including both QA Engineers, for independent domain assessment.
3. Each Engineer returns ACCEPT only for work inside its own domain; otherwise REJECT with a reason. ACCEPT requires explicit in-domain scope. No implementation during assessment.
4. Wait for 25/25 valid responses. No implementation dispatch before this gate.
5. Only the 23 domain Engineers that ACCEPT may implement. Each owns its technical plan, execution, domain testing, correction and evidence-backed PASS. REJECTed Engineers do not implement.
6. Engineer FAIL or QA defect enters REPAIR_REQUIRED and routes to the responsible accepting domain Engineer. The Engineer repairs, executes and self-tests again; relevant QA is repeated.
7. After every accepted domain Engineer has PASS evidence, QA Automation performs final automated testing, followed by QA Testing's independent final verification.
8. TASK_PASS is permitted only after both QA Engineers independently PASS with evidence. Missing evidence, failed gates or unavailable host capabilities never count as PASS.

If all 25 Engineers REJECT, the task is BLOCKED_NO_APPLICABLE_ENGINEER, not an empty successful task.

## Runtime controller

Runtime/Brain.py records task state and enforces the gates in Runtime/brain_tasks.sqlite3. Run commands from the repository root:

\`\`\`bash
python "Intelligent Agent/Intelligent Brain/Runtime/Brain.py" start --task "Describe task" --project-root "C:/path/to/project"
python "Intelligent Agent/Intelligent Brain/Runtime/Brain.py" assessment --task-id TASK_ID --engineer "Backend Engineer" --decision ACCEPT --reason "Backend work required" --scope "API implementation"
python "Intelligent Agent/Intelligent Brain/Runtime/Brain.py" engineer-result --task-id TASK_ID --engineer "Backend Engineer" --result PASS --evidence "Build and test output"
python "Intelligent Agent/Intelligent Brain/Runtime/Brain.py" qa-result --task-id TASK_ID --engineer "QA Automation Engineer" --result PASS --evidence "Automated test report"
python "Intelligent Agent/Intelligent Brain/Runtime/Brain.py" qa-result --task-id TASK_ID --engineer "QA Testing Engineer" --result PASS --evidence "Independent acceptance report"
python "Intelligent Agent/Intelligent Brain/Runtime/Brain.py" status --task-id TASK_ID
\`\`\`

The start command returns 25 dispatch instructions. Implementation dispatch remains empty until all 25 assessments are recorded. State-changing commands require actual evidence.

## Execution boundary

The controller creates dispatch instructions and records results; it does not launch 25 LLM agents or execute project code by itself. The connected IDE AI Agent performs authorized dispatch, file edits, commands and tests through host/MCP capabilities, then submits actual results. MCP Server remains a thin communication gateway. Never fabricate execution, tests or PASS.

## QA ownership

- QA Automation Engineer: final automated verification.
- QA Testing Engineer: separate independent functional, exploratory, edge-case and acceptance verification.
- Both participate in initial 25/25 assessment and later perform distinct final QA gates.
- QA reports defects; the responsible domain Engineer performs repairs.

Do not modify repository-root AGENTS.md. Runtime state stays inside this Runtime folder.
