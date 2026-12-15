# Intelligent System MCP Server

MCP Server AI Agent aur fixed 25-role Engineer Team ke darmiyan direct coordination interface hai. Is implementation ko deleted Intelligent Engine ya Tool Manager folders ki dependency nahi hai.

## Architecture and execution boundary

- Compatible IDE AI Agent (misal ke taur par Kilo Code) MCP stdio ke zariye connect hota hai.
- MCP Server Engineer roles aur unki `instruction.md` files expose karta hai.
- Connected AI Agent prompt analysis, planning, code changes, tool selection aur authorized workspace execution karta hai.
- MCP Server task state, Engineer activity, QA results aur final reports persist karta hai.
- QA ke liye sirf `QA Automation Engineer` aur `QA Testing Engineer` roles hain.

MCP Server khud 25 independent AI models run nahi karta. Yeh AI Agent ko 25 specialized role instructions aur workflow tools deta hai; actual reasoning aur execution connected AI Agent/host ki zimmedari hai.

## Exposed MCP tools

### Connection and discovery
- `system_status` — server, connection aur Engineer profile status.
- `get_system_capabilities` — actual exposed capabilities aur execution boundary.
- `list_engineers` — canonical 25-role list aur missing instruction files.
- `get_engineer_instructions` — selected Engineer ka `instruction.md`.
- `verify_agent_connection` — live MCP request/response handshake record.

### Readiness and evidence
- `run_readiness_audit` — 25 Engineer instruction files aur basic structure check.
- `record_engineer_readiness` — canonical order mein readiness evidence.
- `record_runtime_check` — integration/runtime evidence.
- `get_readiness_report` — evidence-based development gate.

### Task coordination and QA
- `start_task` — persistent task record create karta hai.
- `record_agent_activity` — Engineer assessment, execution aur coordination evidence.
- `record_automation_qa` — QA Automation Engineer ka result.
- `record_manual_qa` — QA Testing Engineer ka result.
- `get_workflow_status` — task, Engineer aur QA progress.
- `generate_task_final_report` — final report generate aur persist karta hai.

## Recommended task workflow

1. AI Agent `verify_agent_connection` call kare.
2. `run_readiness_audit` aur `list_engineers` se actual profile state check kare.
3. `start_task` ke zariye task record create kare.
4. Har task par tamam 25 Engineer instructions canonical order mein read/assess kare aur har assessment ko `record_agent_activity` se evidence ke saath record kare.
5. AI Agent relevant Engineers ke darmiyan dependencies coordinate karke apne host tools se authorized work execute kare. Har meaningful action ka evidence record kare.
6. Tamam 25 assessments ke baad `record_automation_qa` aur `record_manual_qa` call karein. QA failure ho to owning Engineer ke saath fix aur retest karein.
7. `get_workflow_status` se final state verify karein.
8. Controlled stop se pehle `generate_task_final_report` call karein. Completion section report table mein pehle aata hai.

## Setup

1. Python 3.10 ya newer install karein.
2. Dependencies install karein:

   `python -m pip install -r "Intelligent System/MCP Server/requirements.txt"`

3. `mcp-client.example.json` ko apne MCP client ki configuration mein copy karein aur example paths ko local absolute paths se replace karein.
4. IDE/AI Agent reload karein.
5. `system_status`, `get_system_capabilities` aur `verify_agent_connection` call karke actual MCP round trip verify karein.

## Runtime data and safety

- Session state: `MCP Server/runtime/session.json`
- Reports: `MCP Server/runtime/reports/<task_id>.md`
- Runtime data ko Git mein commit na karein.
- Session restart ke baad purana MCP handshake clear hota hai; naya live handshake lazmi hai.
- Reports aur readiness statuses sirf supplied/observed evidence par based hon. Missing evidence ko PASS na banayein.
- MCP Server host ki permissions bypass nahi karta. Host capability ya permission unavailable ho to exact blocker record karein.
- Project-root files aur protected instructions ko tabdeel karne se pehle applicable project authorization aur protected-file rules follow karein.

## Scope limitation

Local readiness audit sirf folder/profile structure verify karta hai. Yeh Kilo Code ka live handshake, AI Agent ki execution ability, OS permissions, desktop GUI behavior, ya external credentials ko khud se prove nahi karta. In cheezon ke liye connected host par real checks aur evidence required hain.
