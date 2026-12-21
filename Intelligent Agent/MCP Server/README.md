# Intelligent Agent MCP Server

Yeh single universal MCP Server hai. MCP-compatible IDE AI clients isi server se connect karte hain. Har client ya Engineer ke liye alag server ya Agent Adapter required nahi.

## Responsibilities

- MCP communication, tool discovery, workspace access, scoped host operations aur raw evidence persistence.
- MCP Server sirf passive connection/capability/evidence gateway hai. Yeh task intake, workflow decisions, Engineer activation/routing, repair ownership, retries, QA gates ya readiness/completion orchestration nahi karta. `record_runtime_check` har QA/readiness attempt ka raw status, evidence, timestamp aur attempt number preserve karta hai; rolling diagnostic history aur total attempt count store hotay hain. Yeh history storage hai, retry decision ya orchestration nahi.
- Intelligent Brain is the single central brain and owns task intake, all-25 activation decisions, operational recovery, defect classification/routing, evidence validation, QA gates and readiness/completion.
- Connected IDE AI Agent authorized host execution actor hai: Brain ke dispatched operations ke mutabiq files, commands, tests, builds, launches aur MCP tools execute karta hai.
- Product/application code defects relevant Domain Engineer repair karta hai. Intelligent Agent ke apne connection, activation, dispatcher, evidence, state aur framework defects Intelligent Brain khud own aur recover karta hai. Detailed mandatory ownership policy: ../Configuration/Failure Ownership and Autonomous Recovery Policy.md.
- Fixed team mein exactly 25 Engineers hain: 23 domain owners aur 2 independent QA owners.

## Autonomous workflow

Client MCP gateway se connect hota hai; workflow policy aur decisions sirf Intelligent Agent/Intelligent Brain ke owner hain. start_task raw task evidence initialize karta hai; woh workflow plan ya Engineer dispatch decide nahi karta. Har normal task mein Brain tamam 25 Engineers ko activate karta hai aur un se structured independent assessments collect karta hai: decision, findings, risks, missing_requirements aur improvement_proposals. Har APPLICABLE Domain Engineer apna technical_plan, planned_files list aur explicit execution_dependencies submit karta hai. Intelligent Brain tamam plans coordinate karke per-deliverable READY_TO_START clearance deta hai; implementation/file claim se pehle yeh clearance zaroori hai. MCP Server workflow decisions nahi karta aur dependency clearance khud issue nahi karta; woh authorized host capabilities aur raw evidence gateway rehta hai. Brain final QA/completion se pehle 25/25 assessments verify karta hai. Sirf APPLICABLE Domain Engineers product/application code implement/self-test karte hain; QA Engineers implementation ke baad independent final testing karte hain.

### Failure ownership boundary

1. Brain pehle root cause classify karta hai; symptom ke naam se owner decide nahi hota.
2. Product/application deliverable ka defect ho to owning Domain Engineer diagnose, repair aur self-test karega.
3. Intelligent Agent framework, MCP connection, Engineer discovery/activation, Brain dispatcher/state, evidence schema ya internal verification defect ho to Intelligent Brain recovery own karega aur apne authorized workflow se resolve karwayega.
4. Host par file edit/command/build/test/launch ki zaroorat ho to connected IDE AI Agent MCP ke zariye operation execute karega. Is se Brain ki decision/orchestration ownership transfer nahi hoti.
5. QA defect report karta hai, product fix nahi karta. Repair ke baad relevant QA retest lazmi hai.
6. MCP Server passive rahega; is mein retry loops, Engineer routing ya orchestration logic add nahi hoga.

During the initial READINESS_ONLY run, Intelligent Brain broadcasts activation to all 25 Engineer roles simultaneously. Each role independently inspects only its own domain read-only and submits a separate report containing activation status (ACTIVATED or ACTIVATION_FAILED), inspected paths, existing assets, missing items, findings and no-project-change evidence. Intelligent Brain collects and validates all 25 individual reports (25/25). The gateway only records these results; it does not sequence or orchestrate the workflow.

Follow AGENTS.md ka matlab sirf plan print karna nahi: live connection, real Brain runtime startup, all 25 parallel Engineer activation/domain-inspection reports, runtime checks, Intelligent Agent framework automated tests, existing prebuilt EXE launches aur real GUI interactions verify karna hai. READINESS_ONLY mein product builds execute nahi honge aur koi product source/test/build artifact modify nahi hoga. Normal DEVELOPMENT tasks mein tamam 25 independent assessments implementation se pehle collect honge. Intelligent Brain hi defect routing, host recovery coordination, evidence/governance gates aur completion decide karta hai.

MCP workspace mutation, file claims, execution records aur READY_TO_START clearance ko 25/25 activation/assessment evidence ke baghair allow nahi karta. Yeh sirf fixed gate evidence validate karta hai; domain applicability, dependency decisions aur workflow orchestration Intelligent Brain ke paas rehti hai.

MCP Server workflow decisions nahi karta aur second brain nahi. Yeh gateway aur host-capability layer hai. MCP protocol kisi external AI client ko force nahi kar sakta; client ko tool results consume karke same task mein execution continue karna hota hai. GUI checks ke liye connected client mein desktop/UI interaction capability zaroori hai.

## Host capabilities and safety

- Workspace-contained read/write and discovery.
- Bounded project test/build commands (Python unittest/pytest, CMake build, .NET build, npm test) through run_project_command.
- launch_project_application launches an existing workspace-contained EXE and returns its process ID. This proves process launch only; QA Testing must separately interact with the GUI.
- install_python_packages installs explicitly named packages into Intelligent Agent/Tool Manager/python-packages/, never the global Python environment.
- Process launch and dependency installation are restricted to their managed operations and recorded through MCP responses. tool_manager_cleanup_audit reports 30-day-unused candidates and managed entries without deleting anything; actual removal requires a separate evidence-backed safety decision and authorized host operation.
- The MCP gateway pre-grants only its bounded project capabilities: workspace read/write, profiled command execution, tool discovery, managed Tool Manager package installation, project EXE launch, logs and QA execution. It does not grant arbitrary shell, arbitrary script, global installation, full-disk access, credential access, or destructive Git.
- Every task-mutating MCP operation fails closed unless the active task has fresh, valid activation and independent assessment evidence for all 25 Engineers. Missing, empty, malformed or unavailable workflow state blocks mutation; it is never treated as permission.

Project-root containment remains enforced. AGENTS.md is protected. All Intelligent Agent runtime state, logs, test data and generated artifacts stay inside Intelligent Agent/.

## Verification

Engine unit tests:
```powershell
cd "Intelligent Agent/Intelligent Brain"
python -m unittest discover -s Tests -v
```

MCP Server unit tests:
```powershell
cd "Intelligent Agent/MCP Server"
python -m unittest discover -s Tests -v
```

Passing unit tests alone do not prove live IDE connectivity, individual activation/response of all 25 Engineers, verification-only plan generation, Tool Manager installation/invocation/cleanup audit, EXE launch, GUI behavior or end-to-end readiness. Those require fresh evidence from the connected host. During initial Follow AGENTS.md, no product development task may be created or executed and no product/application source code may be modified.

## Strict Engineer domain ownership

Every profile returned by get_engineer_instructions is dynamically appended with a mandatory strict domain-boundary instruction. The 23 Domain Engineers must submit an explicit domain_scope object with their report:

- assigned_domain: exact Engineer role name;
- in_scope_deliverables: non-empty list of work owned by that Engineer;
- out_of_scope_domains: explicit list of domains not owned by this assignment;
- cross_domain_changes: must be an empty list;
- scope_violation: must be false.

Before writing a project file, an Engineer must acquire its task-scoped single-writer claim with claim_task_file and release it with release_task_file. The MCP gateway rejects concurrent claims by different Engineers. The MCP reporting tool rejects missing or invalid scope declarations and rejects any reported cross-domain implementation. The Intelligent Brain independently validates the same scope evidence before accepting the Engineer report. Architecture decisions belong to Architecture Engineer; performance profiling, benchmarking and optimization belong to Performance Engineer. Other Engineers may report out-of-domain findings to Intelligent Agent but must not implement them. QA roles final independent verification owners hain aur product fixes nahi karte. QA findings Intelligent Agent ko report hoti hain; Intelligent Brain responsible Domain Engineer ko reactivate karta hai.

## OpenCode client profile

Use `OpenCode.mcp.example.json` as the OpenCode-specific profile reference. Replace both absolute path placeholders with the actual workspace path and merge the `mcp` entry into the active OpenCode configuration. The configured server filename is case-sensitive and must be `Server.py`. A saved profile is not a live connection; confirm the OpenCode MCP status and invoke the exposed tools before starting Brain readiness dispatch.


### Standing authorization and actual host limits

The Brain's one-time standing grant removes repeated prompts for covered project development, managed dependencies, project-bound IDE MCP configuration and supported user-level IDE actions. MCP still independently enforces its bounded tool profiles and the 25/25 assessment gate. The gateway cannot create Windows administrator/UAC rights, disable OS security, access unrelated personal files, or expose a host capability that the IDE client does not provide. A grant in Brain policy never overrides MCP or Windows enforcement.
