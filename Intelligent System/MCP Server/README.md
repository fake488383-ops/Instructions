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

Readiness evidence `MCP Server/runtime/readiness-session.json` mein persist hota hai. MCP process restart par Engineer/runtime/local-audit records restore ho sakte hain, lekin purana Agent connection deliberately clear hota hai; naya `verify_agent_connection` handshake lazmi hai. Is runtime file ko Git mein commit na karo.

## Required live runtime gates

Development readiness additionally requires recorded evidence for all of these integration checks:

- Engine gateway binding, 25-role assessment sequence, dispatch and execution evidence.
- Tool Manager install/update plus live inventory/version verification.
- Gateway health monitoring and reconnect behavior.
- MCP disconnect recovery and process restart/session restoration.
- Task state recovery after restart.
- QA failure repair followed by both QA stages passing again.
- Host permission enforcement and protected-action handling.
- Monitoring, governance, knowledge and improvement checks.

A missing host adapter or unavailable recovery capability must remain BLOCKED/NOT_AVAILABLE. The Agent must not fabricate evidence to satisfy a gate.

## Exposed MCP tools

- `system_status` ab MCP process ki readiness aur live Agent connection ko alag report karta hai. MCP server ka process ready hona Engine/Gateway connected hone ka proof nahi.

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


## Task Final Report tool

The MCP server exposes `generate_task_final_report` as the single canonical report-generation entry point. The connected IDE Agent must call it before every controlled task stop or final response, including PASS, FAIL, BLOCKED, PARTIAL, CANCELLED and interrupted outcomes. Supply actual task evidence for all report sections; do not fabricate missing measurements or test results. The tool renders the canonical Task Final Report Table and persists it under `Intelligent System/Intelligent Engine/Runtime/Reports/`. It never writes to the repository root.

This is an invocation contract, not a guarantee against abrupt host termination. If the IDE Agent or host crashes before invoking the tool, automatic report generation requires a host-provided termination callback/recovery event; absent that capability, the report must be marked unavailable rather than falsely claimed.


## Continuous readiness repair and final gate

Follow Agent Autonomy is also a readiness-only command, equivalent to Follow AGENTS.md. The connected IDE Agent must keep the readiness workflow active while recoverable failures remain: collect evidence, diagnose, route system/infrastructure issues to Intelligent Engine/Tool Manager, route product-domain issues to the responsible Engineer, apply authorized repairs, and rerun failed checks plus relevant regressions. Use backoff and escalate after unsuccessful repair attempts; do not spin in a rapid infinite loop. Stop only when all required gates have evidence-backed PASS or a genuine hard blocker (for example unavailable credentials, host adapter, external service or OS permission) makes further repair impossible. Report such a state as BLOCKED, never READY.

Add actual desktop launch and GUI smoke-test evidence whenever the project/task has a runnable desktop application. A recorded check must identify the exact executable, build mode, launch result, observed UI workflow and evidence. If no runnable application exists, record a justified NOT_APPLICABLE result in the final report rather than inventing a PASS.

The readiness gate must include a real live MCP request/response, bound AgentGateway health and execution round-trip, all 25 Engineer assessments in canonical order, Tool Manager install/inventory verification, recovery/reconnect/session checks, both QA stages, applicable desktop/UI smoke test, and root-cleanliness verification. After any repair, rerun the failed gate and its relevant regressions. READY_FOR_DEVELOPMENT is allowed only when every required applicable gate is PASS and no required gate is missing or BLOCKED.

The final Task Final Report Table is mandatory after every readiness, repair or development task before a controlled stop. The IDE Agent must call generate_task_final_report with actual evidence; include all readiness checks, each Engineer outcome, system repairs, Tool Manager actions, test/GUI evidence, root changes and unresolved blockers.


Required runtime-check identifiers additionally include:

- project_root_cleanliness_and_path_containment — inspect before/after root changes and verify every generated Intelligent System artifact stays under its owning directory.
- desktop_application_launch_and_gui_smoke_test — execute when a runnable desktop application is in scope; use NOT_APPLICABLE with evidence only when no applicable runnable application exists.

Runtime-check status may be PASS, FAIL, BLOCKED or NOT_APPLICABLE. NOT_APPLICABLE requires a specific reason and is accepted only for genuinely inapplicable checks; it must never be used to bypass a failed or unavailable required capability.
