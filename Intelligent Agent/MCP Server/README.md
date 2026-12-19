# Intelligent Agent MCP Server

Yeh single universal MCP Server hai. MCP-compatible IDE AI clients isi server se connect karte hain. Har client ya Engineer ke liye alag server ya Agent Adapter required nahi.

## Responsibilities

- MCP communication, tool discovery, workspace access, scoped host operations aur raw evidence persistence.
- Intelligent Agent operational orchestrator hai: project discovery/initial overview, task planning, har DO Task par tamam 25 Engineers ki activation, assignments, coordination aur recovery. Intelligent Engine governance, monitoring, evidence audit aur readiness/quality gates ka authority hai; yeh product implementation ya task orchestration nahi karta.
- Connected IDE AI Agent host par commands, builds, installs, application launch aur GUI interaction karta hai.
- Fixed team mein exactly 25 Engineers hain: 23 domain owners aur 2 independent QA owners.

## Autonomous workflow

Client autonomous_workflow_contract discover/call kare aur Intelligent Agent/Autonomous Execution Protocol.md follow kare. Har DO Task par start_task call karo aur Orchestrator ka prepare command chalao. Native parallel-subagent capability ke liye alag trusted provider probe mandatory nahi. Kilo Code dispatch mein har `task` call ka exact required shape use karo: `subagent_type="general"`, non-empty role-specific `description`, role-specific `prompt` jismein Engineer ka `Identity/Instruction.md` path ho, aur `background=true`. Tamam 25 calls ek hi assistant message mein issue karo. Engineer role ko prompt mein identify karo; `subagent_type` mein role-name mat do jab tak woh custom Kilo subagent configured na ho. Argument rejection par live task schema inspect karo aur sirf affected unstarted call ko correct karo. Actual dispatch ke baad 25 distinct role-specific responses, unique execution IDs aur inspectable evidence references validate karo. Native task results mein worker IDs, shared session IDs ya timestamps na hon to unhein require ya fabricate na karo; genuine host metadata optional client-reported evidence hai. MCP receipts ko UNVERIFIED/client-reported raw evidence ke taur par store karta hai; Intelligent Agent Runtime aur Intelligent Engine structural completeness validate karte hain. Provider verifier optional hai aur available ho to provenance ko strengthen kar sakta hai; uski absence akelay 25-worker gate ko BLOCKED nahi karti. Canonical order mein assessment decisions record_agent_activity se store karo; MCP arrival/order enforce nahi karta. Har IMPLEMENT Engineer ke liye Orchestrator se task-derived preflight manifest generate karo, get_engineer_execution_context se validated lessons aur actual capability/permission/tool checks lo, phir exact manifest ke against record_engineer_preflight save karo. assign_implementation_engineers sirf Intelligent Agent ka requested owner list SUBMITTED_UNVERIFIED store karta hai; Intelligent Engine independent gate hi assignment accept kar sakta hai. Actual 25 role-specific subagent responses, unique execution IDs aur evidence missing hon to implementation BLOCKED rahegi; provider dispatch proof aur standardized worker/session/timestamp metadata optional hain. Serial fallback ya fabricated proof mana hai. Orchestrator checkpoint/resume APIs task journals Intelligent Agent/Runtime/tasks/ ke andar save karti hain. Follow AGENTS.md readiness-only hai: live connection, Engine startup, 25 real Engineer activations, runtime checks, applicable automated tests, application launch aur real UI interactions independently verify karo.

MCP Server workflow decisions nahi karta aur second brain nahi. Yeh gateway aur host-capability layer hai. `Intelligent Agent/Runtime/Orchestrator.py` operational cohort state/validation logic deta hai; actual subagent dispatch connected IDE client hi karta hai. MCP protocol kisi external AI client ko force nahi kar sakta; client ko tool results consume karke same task mein execution continue karna hota hai. GUI checks ke liye connected client mein desktop/UI interaction capability zaroori hai.

## Host capabilities and safety

- Workspace-contained read/write and discovery.
- Bounded project test/build commands (Python unittest/pytest, CMake build, .NET build, npm test) through `run_project_command`.
- `launch_project_application` launches an existing workspace-contained EXE and returns its process ID. This proves process launch only; QA Testing must separately interact with the GUI.
- `install_python_packages` requires exact package versions and SHA-256 hashes for the complete dependency closure, uses HTTPS PyPI and pip hash enforcement, and installs directly inside the flat `Intelligent Agent/Tool Manager/` root. Global Python is not modified; existing compatible versions are reused and conflicting versions are not overwritten.
- Process launch and dependency installation are restricted to their managed operations and recorded through MCP responses.
- `record_managed_tool_usage` records a real invocation's Engineer, task, evidence and `last_used_at`; the connected AI Agent must call it after each actual use of a managed tool.
- cleanup_unused_managed_tools currently returns BLOCKED and deletes nothing until trusted active-consumer registry attestation is integrated.
- No arbitrary shell, arbitrary script, destructive Git, global software installation, or out-of-workspace access is enabled.

Project-root containment remains enforced. `AGENTS.md` is protected. All Intelligent Agent runtime state, logs, test data and generated artifacts stay inside `Intelligent Agent/`.

## Tool Manager lifecycle contract

The Tool Manager is a flat shared location. Intelligent Agent decides task need and coordinates installs; MCP exposes the host capability only. Python package installation requires exact versions, SHA-256 hashes for the complete dependency closure, HTTPS PyPI and pip hash enforcement.

Actual managed-tool use is recorded through record_managed_tool_usage. The 30-day cleanup capability is currently fail-closed: cleanup_unused_managed_tools returns BLOCKED and deletes nothing because no trusted active-consumer registry verifier is integrated. Do not supply caller-authored lists or JSON to bypass the gate. Re-enable cleanup only after a trusted registry verifier and rollback-safe consumer lifecycle exist.

The server accepts `INTELLIGENT_AGENT_ROOT` only when it resolves to the same Intelligent Agent folder that contains this MCP Server. The obsolete `INTELLIGENT_SYSTEM_ROOT` fallback is ignored. In the IDE MCP config, either omit the root variable (the server resolves its own parent folder) or set `INTELLIGENT_AGENT_ROOT` to the exact `Intelligent Agent` directory; never point it to the repository root or the old `Intelligent System` folder.

## Verification

Engine unit tests:
```powershell
cd "Intelligent Agent/Intelligent Engine"
python -m unittest discover -s Tests -v
```

MCP Server unit tests:
```powershell
cd "Intelligent Agent/MCP Server"
python -m unittest discover -s Tests -v
```

Intelligent Agent Runtime integrity tests (repository root se run karein):
```powershell
python -m unittest discover -s "Intelligent Agent/Runtime/Tests" -v
```

Intelligent Agent Orchestrator tests (repository root se run karein):
```powershell
python -m unittest discover -s "Intelligent Agent/Tests" -v
```

Passing unit tests alone do not prove live IDE connectivity, 25 Engineer activations, EXE launch, GUI behavior or end-to-end readiness. Those require fresh evidence from the connected host.


### Engineer experience and capability verification
Before substantial work, each Engineer retrieves relevant validated lessons from `Intelligent Agent/Runtime/Experience_Store.py`; after work it records only reusable, evidence-backed lessons. The store is persistent JSON under `Intelligent Agent/Runtime/experience/`; it does not itself train or spawn models. Each Engineer must also preflight its `Identity/Capabilities.json`, `Governance/Permissions.json`, and actual connected MCP/host tools. Declared capabilities do not prove installed tools or grant permissions. Missing capabilities/tools are reported and routed to Intelligent Agent/Tool Manager; unsupported actions remain BLOCKED.


## Cohort receipts, preflight and Engineer experience

Caller-supplied dispatch metadata is stored as UNVERIFIED only. Receipts remain client-reported and structurally validated; a trusted IDE/provider verifier is optional. Engine gate actual 25 distinct role-specific assessment decisions, unique execution IDs, task IDs aur evidence validate karega. Native IDE task tool ke unavailable worker/session/timestamp receipts mandatory nahi hain. Do not fabricate worker IDs, execution IDs, timestamps or proof.

For every IMPLEMENT Engineer, Orchestrator prepares a non-empty task-derived manifest covering capabilities, permission scopes, domain permissions and host tools. The Engineer execution context returns this manifest. record_engineer_preflight accepts READY only when each evidence map has exactly the manifest's keys and all items are actually AVAILABLE. Orchestrator and Intelligent Engine independently recheck the manifest. Empty, partial or mismatched evidence cannot pass.

MCP assign_implementation_engineers stores the requested owner list as SUBMITTED_UNVERIFIED. It does not authorize execution. Intelligent Engine independently validates the 25/25 cohort, actual role-specific subagent responses with unique execution IDs (provider verifier optional), exact IMPLEMENT owner list and preflight evidence.

Validated Experience Store lessons can be retrieved before work and recorded after evidence-backed work. Experience_Store.py protects concurrent writers using cross-process locking and atomic replacement.
