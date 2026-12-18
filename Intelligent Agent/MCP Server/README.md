# Intelligent Agent MCP Server

Yeh single universal MCP Server hai. MCP-compatible IDE AI clients isi server se connect karte hain. Har client ya Engineer ke liye alag server ya Agent Adapter required nahi.

## Responsibilities

- MCP communication, tool discovery, workspace access, scoped host operations aur raw evidence persistence.
- Intelligent Agent operational orchestrator hai: project discovery/initial overview, task planning, har DO Task par tamam 25 Engineers ki activation, assignments, coordination aur recovery. Intelligent Engine governance, monitoring, evidence audit aur readiness/quality gates ka authority hai; yeh product implementation ya task orchestration nahi karta.
- Connected IDE AI Agent host par commands, builds, installs, application launch aur GUI interaction karta hai.
- Fixed team mein exactly 25 Engineers hain: 23 domain owners aur 2 independent QA owners.

## Autonomous workflow

Client `autonomous_workflow_contract` discover/call kare aur `Intelligent Agent/Autonomous Execution Protocol.md` follow kare. Har DO Task ke liye pehle `start_task` call karo; phir tamam 25 assessments canonical order mein `record_agent_activity(stage="assessment")` se submit karo. 25/25 complete hone ke baad hi `assign_implementation_engineers` call karke relevant first-23 Domain Engineers select karo. Is se pehle MCP Server implementation assignment, Engineer self-test ya implementation report accept nahi karega. QA roles assessment ke baad apni independent QA tools use karte hain. `Follow AGENTS.md` ka matlab sirf plan print karna nahi: initial readiness-only run mein live connection, real Engine startup, 25 distinct Engineer activations, runtime checks, automated tests, current EXE/application launch aur real GUI interactions verify karna hai. Har normal DO Task par bhi Intelligent Agent tamam 25 Engineers ko canonical order mein activate karta hai; har Engineer apne domain se independent assessment aur improvement opportunities report karta hai, jabke sirf relevant Engineers implementation changes karte hain. Intelligent Agent defects ko responsible Domain Engineer ya connected AI Agent tak route karta aur repair/retest coordinate karta hai. Intelligent Engine evidence, permissions, governance aur QA gates independently audit karta. Repair, self-test aur QA retest repeat hon jab tak tamam mandatory applicable checks pass na hon.

MCP Server workflow decisions nahi karta aur second brain nahi. Yeh gateway aur host-capability layer hai. MCP protocol kisi external AI client ko force nahi kar sakta; client ko tool results consume karke same task mein execution continue karna hota hai. GUI checks ke liye connected client mein desktop/UI interaction capability zaroori hai.

## Host capabilities and safety

- Workspace-contained read/write and discovery.
- Bounded project test/build commands (Python unittest/pytest, CMake build, .NET build, npm test) through `run_project_command`.
- `launch_project_application` launches an existing workspace-contained EXE and returns its process ID. This proves process launch only; QA Testing must separately interact with the GUI.
- `install_python_packages` installs explicitly named packages into `Intelligent Agent/Runtime/Dependencies/python-packages/`, never the global Python environment.
- Process launch and dependency installation are restricted to their managed operations and recorded through MCP responses.
- No arbitrary shell, arbitrary script, destructive Git, global software installation, or out-of-workspace access is enabled.

Project-root containment remains enforced. `AGENTS.md` is protected. All Intelligent Agent runtime state, logs, test data and generated artifacts stay inside `Intelligent Agent/`.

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

Passing unit tests alone do not prove live IDE connectivity, 25 Engineer activations, EXE launch, GUI behavior or end-to-end readiness. Those require fresh evidence from the connected host.
