# MCP Server

MCP Server is the thin connection gateway between compatible AI clients and Intelligent Agent. It forwards requests to Intelligent Brain and contains no task orchestration or domain implementation logic.

## Request flow

AI Agent → MCP Server → Intelligent Brain → 25 Engineers → QA → final task status.

## Exposed MCP tools

| Tool | Purpose |
|---|---|
| \`intelligent_brain_status\` | Check Brain API and workflow-controller health. |
| \`submit_task\` | Create a task and receive assessment dispatch instructions for all 25 Engineers. |
| \`submit_engineer_assessment\` | Record APPLICABLE/REVIEW_ONLY/NOT_APPLICABLE, reason, scope and Engineer-owned technical plan. |
| \\`authorize_engineer_implementation\\` | Request per-Engineer READY_TO_START clearance after dependency coordination. |\n| \\`submit_engineer_result\\` | Record a cleared domain Engineer's execution, self-test and PASS/FAIL evidence. |\n| \`submit_qa_result\` | Record final QA Automation or QA Testing result; route a defect to its owner. |
| \\`get_task_status\\` | Retrieve assessments, plans, clearances, implementation results, QA gates and task status. |\n| \\`get_task_report\\` | Retrieve the structured Task Final Report. |\n
## Workflow contract

Intelligent Brain dispatches the task to all 25 Engineers. Every Engineer submits APPLICABLE, REVIEW_ONLY or NOT_APPLICABLE. No implementation is permitted until 25/25 assessments are recorded. APPLICABLE Domain Engineers submit their own planned_files and execution_dependencies. Intelligent Agent coordinates those plans and requests individual READY_TO_START clearances; independent deliverables may run in parallel, while dependent work waits for prerequisites to PASS. Only cleared APPLICABLE Domain Engineers implement and self-test. QA Automation then performs final automated verification, followed by QA Testing's independent verification. TASK_PASS requires both QA approvals with evidence. Performance Engineer assesses performance implications on every development task.

## Requirements and setup

Python 3.10+ is recommended. Install dependencies:

\`\`\`bash
python -m pip install -r "Intelligent Agent/MCP Server/requirements.txt"
\`\`\`

Environment variables:

| Variable | Default | Purpose |
|---|---|---|
| \`INTELLIGENT_BRAIN_URL\` | \`http://127.0.0.1:8765\` | Brain API base URL. |
| \`INTELLIGENT_PROJECT_ROOT\` | Empty | Default project root for submitted tasks. |
| \`INTELLIGENT_BRAIN_TIMEOUT\` | \`30\` | API request timeout in seconds. |

Start Brain API first:

\`\`\`bash
python "Intelligent Agent/Intelligent Brain/server.py"
\`\`\`

Then start the MCP gateway:

\`\`\`bash
python "Intelligent Agent/MCP Server/server.py"
\`\`\`

The MCP gateway uses stdio transport. Configure the AI client to launch this command using its existing MCP configuration; do not create duplicate MCP configuration files.

## Execution boundary

MCP Server only forwards API requests. The Brain state controller records and validates workflow transitions. The connected IDE AI Agent performs authorized host-side dispatch, file edits, commands and tests, then submits actual evidence. MCP handshake or tool discovery alone does not prove task execution or development readiness.

Do not modify repository-root AGENTS.md.
