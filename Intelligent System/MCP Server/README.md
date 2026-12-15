# Intelligent System MCP Server

MCP Server IDE AI Agent aur Intelligent System ke darmiyan single stdio MCP connection provide karta hai. Is document mein sirf MCP setup, connection verification, exposed MCP tools aur readiness protocol define hain.

System-wide policies `Intelligent System/README.md` mein, Engine orchestration `Intelligent Engine/README.md` mein, tools lifecycle `Tool Manager/README.md` mein aur Engineer duties unke respective folders mein authoritative hain.

## Multi-agent connection model

Intelligent System kisi ek vendor ya IDE par locked nahi hai. Kilo Code, Claude Code, OpenCode, Google Antigravity aur doosre compatible agents connect ho sakte hain jab woh MCP client ya supported host adapter provide karein. MCP ke ilawa CLI, API aur SDK adapters bhi common `AgentGateway` contract implement kar sakte hain. `Execution/gateway.py` connected adapters register/select aur required methods validate karta hai. Sirf adapter register hone se live agent execution prove nahi hota; actual host connection aur task round-trip evidence lazmi hai.

## Connection purpose

- Compatible IDE AI Agent ko Intelligent System MCP tools expose karna.
- MCP request/response communication verify karna.
- Engine readiness audit ke liye MCP interface provide karna.
- Actual runtime status aur readiness evidence report karna.

MCP Server khud product development execute karne wala agent nahi aur na hi Intelligent Engine ka replacement hai.

## First-run readiness protocol

User command `Follow AGENTS.md` ya uske recognized aliases par IDE Agent readiness-only mode mein kaam kare. Product feature development tab tak start na ho jab tak actual readiness report `READY_FOR_DEVELOPMENT` na de.

1. `verify_agent_connection` call karke live MCP request/response round trip prove karo.
2. `run_readiness_audit` call karke Engine structure, configuration, Engineer profiles, CI workflow, imports aur Python tests audit karo.
3. Tamam 25 Engineer roles ko canonical order mein review karo. Har real result `record_engineer_readiness` se record karo.
4. Required runtime/integration checks execute karke actual evidence `record_runtime_check` se record karo.
5. `get_readiness_report` call karo.
6. Actionable local failures ko repair aur retest karo. External credential, unavailable host capability ya genuine permission blocker par `BLOCKED` report karo; endless retries na karo.
7. Development readiness sirf tab report karo jab actual result `READY_FOR_DEVELOPMENT` ho.

Readiness session agar in-memory ho to MCP Server restart ke baad connection aur audit dobara run karna zaroori hai.

## Exposed MCP tools

- `system_status`
- `get_system_capabilities`
- `list_engineers`
- `get_engineer_instructions`
- `verify_agent_connection`
- `run_readiness_audit`
- `record_engineer_readiness`
- `record_runtime_check`
- `get_readiness_report`

Actual tool availability ko connected MCP server se discover karo. Is list ka documentation live exposure ka proof nahi.

## Setup

1. Python 3.10 ya newer use karo.
2. Dependencies install karo:

   `python -m pip install -r "Intelligent System/MCP Server/requirements.txt"`

3. `mcp-client.example.json` ko MCP client configuration ke taur par use karo; example paths ko local absolute paths se replace karo.
4. IDE ko reload/restart karke MCP connection establish karo.
5. `verify_agent_connection` aur `get_system_capabilities` call karke live connection verify karo.

## Evidence and limitations

- Green MCP indicator akela successful request/response proof nahi.
- Local unit-test success live AgentGateway execution, Engineer activation ya desktop UI behavior prove nahi karta.
- Evidence fields actual operations aur outputs ko describe karein; fabricated PASS mana hai.
- MCP Server ke paas desktop UI testing ka substitute nahi. Actual host-side UI access QA Testing Engineer aur connected IDE Agent tools par depend karta hai.
- Owner ki standing project authorization global OS/host permissions bypass nahi karti. Unavailable permissions ya adapters ko exact blocker ke saath report karo.

## Implementation boundary

Intelligent Engine implementation `Intelligent System/Intelligent Engine/` mein hai. MCP Server us Engine ke readiness/connection interfaces expose karta hai; actual task reasoning aur host execution connected IDE AI Agent ke real AgentGateway par depend karte hain.

## READ-ONLY first-run readiness mode

When the user says Follow AGENTS.md without assigning a development task, the IDE Agent must run verification only. No source/configuration edits, builds, repairs, tool installation/update/removal, migrations, cleanup or permission changes are allowed.

1. Discover MCP tools and prove the live connection with verify_agent_connection.
2. Run run_readiness_audit and inspect existing structure, configuration, Engineer profiles and tests without modifying project assets.
3. Assess all 25 Engineers individually in canonical order. Require actual profile loading and connected AgentGateway self-check evidence; folder presence is not activation.
4. Record actual evidence for all runtime integrations through record_runtime_check. Missing adapter capability must be BLOCKED/NOT_AVAILABLE, never PASS.
5. QA Automation Engineer identifies required tools and inspects Tool Manager registry plus live installed inventory/version/health. In this mode it must not install/update/remove/configure tools.
6. QA Testing Engineer verifies safe existing Debug and Release launch and real GUI observation. Do not build or repair. Use a disposable profile where possible; if safe isolation, app binaries or UI automation are unavailable, report BLOCKED.
7. Retry only safe read-only transient checks with a finite limit. Never enter an infinite repair/retry loop.
8. get_readiness_report may return READY_FOR_DEVELOPMENT only when local audit, live MCP, all 25 Engineer checks and every runtime check are evidence-backed PASS. Otherwise return NOT_READY.
9. Stop after the final report and wait for the user's development task.

Required runtime evidence must include Engine gateway binding, 25-role assessment sequence, execution dispatch, evidence validation, QA Automation, QA Testing, monitoring, recovery/retry, governance approval, knowledge/history, Tool Manager live inventory, Debug/Release launch, desktop GUI observation and read-only scope.

Tool installation is intentionally deferred until the user gives a development task. This prevents a verification-only command from changing the machine or project.