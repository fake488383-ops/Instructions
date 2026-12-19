# Intelligent Agent MCP Server

Yeh single universal MCP Server hai. MCP-compatible IDE AI clients isi server se connect karte hain. Har client ya Engineer ke liye alag server ya Agent Adapter required nahi.

## Responsibilities

- MCP communication, tool discovery, workspace access, scoped host operations aur raw evidence persistence.
- Intelligent Agent operational orchestrator hai: project discovery/initial overview, task planning, har DO Task par tamam 25 Engineers ki activation, assignments, coordination aur recovery. Intelligent Engine governance, monitoring, evidence audit aur readiness/quality gates ka authority hai; yeh product implementation ya task orchestration nahi karta.
- Connected IDE AI Agent host par commands, builds, installs, application launch aur GUI interaction karta hai.
- Fixed team mein exactly 25 Engineers hain: 23 domain owners aur 2 independent QA owners.

## Autonomous workflow

Client autonomous_workflow_contract discover/call kare aur Intelligent Agent/Autonomous Execution Protocol.md follow kare. Har DO Task par start_task call karo aur Orchestrator ka prepare command chalao. Parallel capability probe ko sirf trusted IDE/provider verifier authenticate kar sakta hai; self-asserted verified=true, probe IDs, timestamps ya worker IDs proof nahi. Har dispatch receipt bhi trusted provider verifier se authenticate honi chahiye. Current MCP Server receipts ko UNVERIFIED evidence ke taur par store karta hai; yeh receipt verification nahi karta aur 25-worker gate tab tak BLOCKED rahega jab tak trusted verifier integrated na ho. Canonical order mein assessment decisions record_agent_activity se store karo; MCP arrival/order enforce nahi karta. Har IMPLEMENT Engineer ke liye Orchestrator se task-derived preflight manifest generate karo, get_engineer_execution_context se validated lessons aur actual capability/permission/tool checks lo, phir exact manifest ke against record_engineer_preflight save karo. assign_implementation_engineers sirf Intelligent Agent ka requested owner list SUBMITTED_UNVERIFIED store karta hai; Intelligent Engine independent gate hi assignment accept kar sakta hai. Trusted dispatch proof unavailable ho to implementation BLOCKED rahegi; serial fallback ya fabricated proof mana hai. Orchestrator checkpoint/resume APIs task journals Intelligent Agent/Runtime/tasks/ ke andar save karti hain. Follow AGENTS.md readiness-only hai: live connection, Engine startup, 25 real Engineer activations, runtime checks, applicable automated tests, application launch aur real UI interactions independently verify karo.

MCP Server workflow decisions nahi karta aur second brain nahi. Yeh gateway aur host-capability layer hai. `Intelligent Agent/Runtime/Orchestrator.py` operational cohort state/validation logic deta hai; actual subagent dispatch connected IDE client hi karta hai. MCP protocol kisi external AI client ko force nahi kar sakta; client ko tool results consume karke same task mein execution continue karna hota hai. GUI checks ke liye connected client mein desktop/UI interaction capability zaroori hai.

## Host capabilities and safety

- Workspace-contained read/write and discovery.
- Bounded project test/build commands (Python unittest/pytest, CMake build, .NET build, npm test) through `run_project_command`.
- `launch_project_application` launches an existing workspace-contained EXE and returns its process ID. This proves process launch only; QA Testing must separately interact with the GUI.
- `install_python_packages` installs task-required Python packages directly inside the flat `Intelligent Agent/Tool Manager/` root, never the global Python environment. Its Tool Manager path is exposed in the MCP response and injected as `PYTHONPATH` for `run_project_command`, so commands executed through that capability can import the managed packages. Existing compatible versions are reused; version conflicts are reported instead of silently overwritten.
- Process launch and dependency installation are restricted to their managed operations and recorded through MCP responses.
- `record_managed_tool_usage` records a real invocation's Engineer, task, evidence and `last_used_at`; the connected AI Agent must call it after each actual use of a managed tool.
- `cleanup_unused_managed_tools` removes eligible managed Python distributions only after 30 days without recorded use, explicit active-task/consumer/rollback/task-requirement checks, reverse-dependency checks and project-manifest reference checks. Unknown or unsafe cases are retained. Global tools and desktop applications are outside its removal scope.
- No arbitrary shell, arbitrary script, destructive Git, global software installation, or out-of-workspace access is enabled.

Project-root containment remains enforced. `AGENTS.md` is protected. All Intelligent Agent runtime state, logs, test data and generated artifacts stay inside `Intelligent Agent/`.

## Tool Manager lifecycle contract

The Tool Manager is a flat shared location. The MCP server exposes host capabilities only; it does not decide which Engineer needs a tool or coordinate the workflow. Intelligent Agent owns that coordination, and Intelligent Engine reports 30-day-unused candidates as governance data.

At Engine startup/workflow entry, the connected AI Agent reads the lifecycle candidates and invokes `cleanup_unused_managed_tools` with four evidence-based lists: `active_task_tool_names`, `active_consumer_tool_names`, `rollback_required_tool_names` and `task_required_tool_names`. An empty list means that category was actually checked and no tool is affected; unknown status must not be represented as empty. The cleanup call also requires non-empty written evidence of the live active-task, running-process/consumer, rollback and current-task checks. Cleanup only removes files owned by a verified Python distribution under Tool Manager. The operation records removals in Engine runtime metadata. The 30-day cleanup is triggered by an active Engine/connected workflow invocation; no claim of background cleanup while the host is stopped is made.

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

Intelligent Agent orchestrator tests (repository root se run karein):
```powershell
python -m unittest discover -s "Intelligent Agent/Tests" -v
```

Passing unit tests alone do not prove live IDE connectivity, 25 Engineer activations, EXE launch, GUI behavior or end-to-end readiness. Those require fresh evidence from the connected host.


### Engineer experience and capability verification
Before substantial work, each Engineer retrieves relevant validated lessons from `Intelligent Agent/Runtime/Experience_Store.py`; after work it records only reusable, evidence-backed lessons. The store is persistent JSON under `Intelligent Agent/Runtime/experience/`; it does not itself train or spawn models. Each Engineer must also preflight its `Identity/Capabilities.json`, `Governance/Permissions.json`, and actual connected MCP/host tools. Declared capabilities do not prove installed tools or grant permissions. Missing capabilities/tools are reported and routed to Intelligent Agent/Tool Manager; unsupported actions remain BLOCKED.


## Cohort receipts, preflight and Engineer experience

Har assessment ke saath unique `execution_id` aur `dispatch_receipt` (unique worker ID, shared dispatch session, overlapping ISO timestamps aur evidence reference) collect karo. `record_assessment_dispatch_receipt` se tamam 25 receipts persist karo. Har `IMPLEMENT` Domain Engineer ke liye `get_engineer_execution_context` call karo; yeh validated Experience Store lessons load karta aur capability, permission aur actual host-tool preflight evaluate karta hai. Result ko `record_engineer_preflight` se persist karo. Orchestrator validation payload mein `preflight_results` bhi do. MCP `assign_implementation_engineers` tabhi allow karega jab 25/25 unique overlapping worker receipts aur tamam selected Engineers ka READY preflight ho. Implementation aur verification ke baad reusable, evidence-backed lessons `record_engineer_experience` se save karo. Missing ya blocked preflight par implementation fail-closed rahegi.


## Passive evidence gateway and concurrency boundary

MCP tool calls perform basic input validation and store raw evidence only. Assessment sequencing, assignment acceptance, task progression, retry/recovery and workflow decisions belong to Intelligent Agent; Intelligent Engine independently audits evidence. The MCP assignment tool returns SUBMITTED_UNVERIFIED and never grants implementation permission.

Mutating MCP session tools and Tool Manager state tools are serialized within one MCP server process and use unique atomic temporary files. Experience_Store.py additionally uses cross-process file locking. Running multiple MCP server processes against the same JSON session state is unsupported until a shared transactional database replaces the JSON store.

## Trusted parallel dispatch and preflight

No number of caller-supplied worker IDs, execution IDs, overlapping timestamps or evidence references can prove independent workers. A trusted IDE/provider attestation verifier is required for both capability probes and individual dispatch receipts. No such verifier is currently integrated, therefore the 25-worker gate must remain BLOCKED and must not be bypassed by serial dispatch.

A READY preflight requires a non-empty task-derived manifest for all four categories: capabilities, permission scopes, domain permissions and host tools. The evidence keys must exactly match that manifest. Empty, partial or mismatched maps cannot produce READY.

Tool installation requires exact version pins and SHA-256 hashes for the complete dependency closure, HTTPS PyPI and pip hash enforcement. Tool cleanup returns BLOCKED and deletes nothing until a trusted active-consumer registry verifier is integrated.
