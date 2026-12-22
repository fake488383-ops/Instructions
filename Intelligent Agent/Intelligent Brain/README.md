# Intelligent Agent

Yeh document Intelligent Agent domain ka **single system-wide authority** hai. Is mein sirf woh policies aur information hain jo poore system, tamam components aur tamam Engineers par apply hoti hain. Kisi component ki internal implementation ya operational details us component ke apne README mein rahengi.

## System architecture

| Component | System-wide role |
|---|---|
| Compatible AI Agent(s) | Vendor-neutral reasoning aur direct MCP tool execution |
| MCP Server | IDE AI Agent aur Intelligent Agent ke darmiyan MCP connection |
| Intelligent Agent | Main domain/container for the system's operational components |
| Intelligent Brain | Single central brain: task analysis, all-25 activation, Engineer-plan coordination, monitoring, governance, verification, QA gates, recovery and reporting |
| Engineer Team | Fixed 25 specialist Engineers; har Engineer apne domain ka owner |
| Shared tools | `Intelligent Agent/Tools/`; tools discover/install hon jab kisi Engineer ki real task need ho |

**Intelligent Agent main domain hai aur Intelligent Brain iska aik hi central brain hai.** Task analysis, Engineer activation, unke independent technical plans ki coordination, monitoring, governance, evidence verification, auditing, QA gates, recovery aur final reporting sab Intelligent Brain ke andar hotay hain. Technical domain planning har relevant Engineer khud karta hai. Koi separate Monitor ya Evaluation Engine nahi.

Connected IDE AI Agent model/host execution actor hai jo MCP tools invoke karta hai. Intelligent Brain task lifecycle aur Engineer orchestration manage karta hai. Intelligent Brain decisions, evidence, permissions aur quality gates verify karta hai. MCP Server sirf connection aur authorized host capabilities deta hai. Documentation live capability ka proof nahi; runtime evidence zaroori hai.

## Mandatory failure ownership boundary

This rule applies to every development task, readiness check, repair cycle and QA finding:

| Failure location | Accountable repair owner | Execution actor |
|---|---|---|
| Product/project source, product configuration, application behavior, project build or product tests | Exact responsible Domain Engineer | Connected IDE AI Agent performs authorized changes |
| Intelligent Agent infrastructure: MCP integration/server, Brain runtime/API/dispatcher/state, Engineer discovery/activation, orchestration, readiness framework, evidence pipeline or shared tool-management framework | Intelligent Brain | Connected IDE AI Agent performs authorized host/file/process/command operations |
| Proven external blocker: missing credential, permission, administrator authority, hardware, external service or host capability | Intelligent Brain owns diagnosis and checkpoint; no component may claim a repair | Authorized actor only after the blocker is resolved |

Project defects must never be repaired by Brain in place of the owning Domain Engineer. System/infrastructure defects must never be misrouted to product Engineers. In a development task, QA submits SYSTEM scope when it detects a framework/host/MCP/Brain defect; Brain opens SYSTEM_RECOVERY_REQUIRED and receives actual recovery evidence through submit_system_recovery_result. After system recovery PASS, both QA gates reset and run independently again. PROJECT QA failures continue to require an APPLICABLE Domain Engineer as repair owner. Brain remains accountable for system recovery even when the connected IDE AI Agent must execute host operations. If MCP is down, MCP tools are unreachable; use an already available authorized local/host channel for bootstrap repair. If Brain is down, the IDE AI Agent may perform restricted bootstrap recovery, then hand control back to Brain for verification. If no alternate authorized channel exists, preserve the checkpoint and report a genuine blocker.

For every recoverable failure, continue diagnosis → owner routing → repair → owner self-test → targeted/regression retest → independent QA where applicable → fresh evidence → Brain re-audit. A failure report is not a terminal result. Stop only after mandatory checks pass or a genuinely external blocker is proven.

## Autonomous Evolution — System Recovery

Intelligent Brain owns the central capability at:

`Intelligent Brain/Autonomous Evolution/Autonomous_System_Recovery.py`

The capability classifies persisted readiness failures by the ownership boundary, prepares owner-routed repair plans, and defines the required retest sequence. Product checks route to the exact Domain Engineer; Intelligent Agent infrastructure checks route to Intelligent Brain, with the connected IDE AI Agent as host execution actor. BLOCKED is a hard external blocker only when evidence explicitly proves a missing external authority, credential, permission, hardware, service or host capability; otherwise it remains eligible for diagnosis and recovery.

The recovery lifecycle is:

`Evidence → Diagnosis → Owner Routing → Authorized Repair → Owner Self-Test → Targeted Retest → Regression Tests → Independent QA → Persist Fresh Evidence → Brain Re-Audit`

The Brain decides, coordinates and audits; the connected IDE AI Agent performs authorized host-side file and command operations; MCP remains a gateway only. The capability never claims to have executed a repair or test. It does not bypass host permissions, modify protected `AGENTS.md`, or authorize destructive operations. Recoverable failures continue through materially changed repair strategies; a proven external blocker is preserved as a resumable checkpoint.

## Configuration and project tooling

Runtime and test instructions live with their owning components. Run the Brain unit tests from the `Intelligent Agent/` directory with:

```powershell
python -m unittest discover -s "Intelligent Brain/Tests" -p "Test_*.py"
```

No separate `Configuration/` directory or custom pytest configuration is required by the current repository layout.

## Authoritative documentation map

Har topic ki detailed information usi ke owner document mein rakhi jayegi. Doosri files sirf is map ka reference dein gi; poori policy dobara copy nahi karengi.

| Topic | Authoritative location |
|---|---|
| System architecture, system-wide Golden Rules, standing authorization, overall task lifecycle aur final report policy | This file |
| Intelligent Brain ki orchestration, activation, report handling aur recovery | `Intelligent Brain/README.md` aur `Intelligent Brain/Runtime/Brain.py` |
| Intelligent Brain ka autonomous failure diagnosis, repair routing aur retest planning | `Intelligent Brain/Autonomous Evolution/Autonomous_System_Recovery.py` |
| Intelligent Brain ki central orchestration, monitoring, governance, verification aur audit responsibilities | `Intelligent Brain/README.md` aur `Intelligent Brain/Runtime/Brain.py` |
| MCP setup, connection, MCP tools aur readiness checks | `MCP Server/README.md` |
| Universal autonomous execution, repair/retest aur readiness protocol | `Engineer Team/Instruction.md` aur `Engineer Team/REPORTING.md` |
| Product-vs-framework failure ownership aur autonomous recovery lifecycle | `Engineer Team/REPORTING.md` |
| 25 Engineer roles, canonical order, autonomy aur domain ownership | `Engineer Team/Instruction.md` |
| Shared tool storage aur usage policy | `Tools/` aur is README ka Tools Library section |
| Har Engineer ki detailed domain responsibilities aur apne artifacts | Respective Engineer folder |

## Mandatory bootstrap order

Har project-root startup par AI Agent is order ko follow karega:

1. Root `AGENTS.md` read kare.
2. `Intelligent Agent/CONNECT.md` read aur execute kare. Current AI client ki MCP configuration inspect/reuse kare, `Intelligent Agent/MCP Server/server.py` launch/reload kare, phir live MCP handshake aur tools discovery verify kare.
3. Sirf successful live handshake aur tools discovery ke baad is `README.md` ko system-wide operating instructions ke taur par read kare aur neeche diya gaya required reading order follow kare.
4. Agar MCP launch, handshake ya tools discovery fail ho, product task start na kare. Isay Intelligent Agent infrastructure failure classify karo. Connected IDE AI Agent already available authorized local/host channel se Brain/MCP startup ya configuration repair kare, phir live health invocation aur handshake dobara verify kare. Brain runtime unavailable ho to restricted bootstrap recovery ke baad control restored Brain ko wapas do. Sirf jab alternate authorized channel, permission ya required external dependency genuinely unavailable ho tab checkpoint preserve karke `NOT CONNECTED` ya `CONFIGURED — NOT VERIFIED` report karo. MCP tool listing Brain runtime ya task execution ki health ka proof nahi hai; woh alag se verify hogi jab relevant workflow authorized ho.

`Follow AGENTS.md`, `Follow Agent Roadmap`, or `Follow Agent Root` is bootstrap sequence ko start karne ke liye user ka trigger phrase hai; yeh kisi AI client ka universal built-in command nahi. Client ko workspace files read karne, MCP configuration update karne aur server reload/approval karne ki required access honi chahiye.

## Trigger behavior

User ke `Follow AGENTS.md`, `Follow Agent Roadmap` ya `Follow Agent Root` kehne par bootstrap sequence start hota hai. Yeh phrase AI client ko khud se naya MCP protocol nahi deta; connected client ko workspace aur MCP settings access karni hoti hain. `CONNECT.md` client config ko inspect/reuse karta hai, actual workspace se absolute paths resolve karwata hai, Brain API aur MCP server launch/reload karwata hai, phir live handshake, tools/list aur Brain health-tool invocation verify karwata hai. Sirf in sab ke baad yeh README read aur execute hota hai.

Pehli successful connection ke baad client `create_readiness_plan` invoke karta hai. Phir `get_readiness_next` → actual host action → `record_runtime_check` → `get_readiness_status` ka loop chalata hai. Brain har check aur har evidence attempt persist karta hai. 25 Engineers ki readiness activation tabhi PASS ho sakti hai jab 25 unique canonical Engineer reports milen aur sab `ACTIVATED` hon. Koi product development task create nahi hota; yeh pehla run READINESS_ONLY hota hai.

## Startup and execution ownership

The single Intelligent Brain runtime entry point is `Intelligent Agent/Intelligent Brain/Runtime/Brain.py`.

The protected project-root `AGENTS.md` is the discovery entry point and must never be changed without explicit owner permission. The connected IDE AI Agent connects through the single MCP Server. Intelligent Brain owns task intake, broadcast activation of all 25 Engineers, report collection, execution coordination and recovery. Intelligent Brain internally validates decisions, evidence, permissions and QA gates. The client follows this protocol and continues the same task through autonomous repair/retest cycles until every mandatory check passes or a genuine hard blocker prevents further authorized progress.

`Intelligent Brain/Runtime/Brain.py` is the single runtime for orchestration and internal verification. The connected IDE AI Agent performs authorized host actions through MCP, while Intelligent Brain manages the operational workflow. Intelligent Brain recommendations/contracts are not proof of execution; only captured operation evidence counts.

### Mandatory execution-dispatch loop

The first `Follow AGENTS.md` / `Follow Agent Roadmap` response is not complete when it only prints a readiness status or execution contract. The connected IDE AI Agent MUST execute the Brain dispatcher as a checkpoint loop:

1. Run `python "Intelligent Agent/Intelligent Brain/Runtime/Brain.py" --readiness-plan` and capture the returned structured plan. Record the actual output with `record_runtime_check` under `brain_plan_generation_no_execution`; never submit a template as evidence.
2. Run `python "Intelligent Agent/Intelligent Brain/Runtime/Brain.py" --readiness-next`. Execute the single returned action using the named MCP tool(s) or authorized host operation.
3. Persist the real result through the specified MCP evidence tool. Then run `--readiness-next` again. Repeat until the dispatcher returns `COMPLETE` or a genuine external hard blocker is proven.
4. For RECOVERY_REQUIRED, first classify the demonstrated root cause. Product/application defect → exact owning Domain Engineer repairs and self-tests. Intelligent Agent/MCP connection, Engineer discovery/activation, Brain dispatcher/state, evidence schema or readiness-framework defect → Intelligent Brain owns diagnosis, repair decisions, dispatch and re-audit; the connected IDE AI Agent executes authorized host operations. If MCP is unavailable, use only an already available authorized alternate local/host channel to restore it; if Brain is unavailable, use restricted bootstrap recovery and hand control back to Brain for verification. QA independently retests as applicable. Follow the mandatory Engineer Team/REPORTING.md; change strategy after an unsuccessful attempt and never replay the same failed action blindly.
5. After each checkpoint, use `--readiness-status` to verify the gate. Missing action results, missing MCP records, stale evidence or unexecuted recommendations are not completion.

The Brain dispatcher chooses and sequences actions; it does not impersonate the connected IDE agent or directly edit files. The IDE agent performs host operations and invokes MCP. MCP remains a passive connection/capability/evidence gateway. Keep READINESS_ONLY product-source restrictions and protected `AGENTS.md` intact.

For the first connected run, perform READINESS_ONLY verification. This is a framework-and-environment readiness check, not a development task. Brain's `READINESS_CHECKS` is the executable source of truth and currently contains these 12 evidence gates:

1. **MCP live connection:** real process, handshake, tool discovery and successful Brain status invocation.
2. **Workspace environment:** actual project root, runtime paths and authorized workspace boundaries.
3. **Brain runtime:** imports, API health, persistent state and readiness/task entry points.
4. **Internal verification:** real evidence validation, state persistence, workflow gates and recovery ownership checks.

   Brain-owned readiness gates are evidence-enforced, not self-declared. `brain_runtime` PASS requires executed commands, exit code 0, and separate PASS evidence for `brain_imports`, `api_health`, `persistent_state`, `readiness_state`, and `task_intake`. `internal_verification` PASS requires executed commands, exit code 0, separate PASS evidence for `evidence_validation`, `state_persistence`, `assessment_gate`, `recovery_routing`, and `readiness_dispatcher`, plus actual Brain test-suite counts with zero failures and errors. A summary or a folder/file existence check alone can never satisfy these gates.
5. **Brain autonomous evolution:** manager, evolution tests, a non-persistent capability-discovery/proposal-planning probe, 25/25 assessment and QA lifecycle/tool integration availability.
6. **Engineer profiles:** exactly 25 canonical profiles and their instruction/capability entry points.
7. **Engineer activation:** one parallel broadcast and 25 unique individual ACTIVATED reports with observable broadcast evidence.
8. **Engineer autonomous evolution:** all 25 Engineers run a non-persistent capability-discovery/validation probe or submit evidence-backed NO_GAP. No permanent capability, instruction, permission or product change is allowed during READINESS_ONLY.
9. **Engineer-driven tool management:** all 25 Engineers report `tool_needs` (empty list is valid). Brain reuses existing tools and validates only missing, justified requests. Kilo Code executes the install contract directly into `Intelligent Agent/Tools/<tool-id>/`, verifies the pinned version and real invocation, and submits evidence through `submit_tool_install_result`; Brain registers only verified results. No predefined global tool bundle.
10. **File ownership and cleanliness:** approved workspace containment, ownership boundaries, protected `AGENTS.md` unchanged, and project root clean.
11. **QA Automation:** run the existing Intelligent Agent framework test suites and report real suite counts, exit codes and logs. Product test assets are inspected but not created.
12. **QA Testing:** independently decide relevant verification from actual project contents, source, build definitions and user-visible behavior. When a relevant desktop application has a runnable EXE/build target, QA Testing must launch the actual application when safe and permitted, then manually verify startup, UI, controls and task-relevant end-to-end workflows. If no desktop EXE exists but another relevant testable target is available, verify that target manually. Return evidence-backed `NOT_APPLICABLE` only when no relevant testable target exists. If a discovered EXE cannot safely or successfully launch, report exact blocker/failure evidence and do not claim PASS.

## READINESS_ONLY — parallel Engineer inspection

Intelligent Brain broadcasts all 25 Engineer roles together. The connected IDE AI Agent dispatches them concurrently; a dispatch request alone is not proof of activation. Each Engineer independently loads its own role instructions, performs a read-only inspection within its domain and submits one report with activation status, inspected paths/assets, findings, risks, improvement proposals, an `evolution_probe`, and `tool_needs`. Each evolution probe records `PASS` or evidence-backed `NO_GAP`, method and inspectable evidence, with `persistent_changes: []`. Each tool-needs report explicitly contains a list, even when empty. Brain accepts the gate only after 25 unique canonical reports validate.

QA Automation runs the framework test suites independently. QA Testing selects relevant checks itself. Empty folders, absent product code, absent tests or absent runnable application targets are findings, not activation failures. QA Testing may report `NOT_APPLICABLE` only with completed discovery, searched paths, reason and evidence. Do not force application launch, build, or generation of product files during READINESS_ONLY.

## Recovery and readiness final gate

For every recoverable failure, persist the actual failure evidence, identify the correct owner, repair through the authorized execution actor, run owner self-tests, targeted/regression checks and independent QA where relevant, then submit fresh evidence for Brain re-audit. Intelligent Brain owns Intelligent Agent/MCP/Brain/dispatcher/evidence/readiness infrastructure defects; the connected IDE AI Agent performs authorized host-side operations. Product defects are routed to the exact owning Domain Engineer. MCP remains a thin gateway. Do not route Brain infrastructure defects to product Engineers or let Brain replace a product Engineer.

Continue the dispatcher until all required checks are PASS or permitted evidence-backed NOT_APPLICABLE. A proven external permission/credential/host capability blocker or genuine approval-required unsafe action is the only reason to pause. Any missing, stale, fabricated or unverified evidence keeps readiness NOT READY. No product source or deliverable changes are allowed during READINESS_ONLY; authorized repairs to Intelligent Agent infrastructure remain within `Intelligent Agent/`.

After all checks, obtain the complete evidence history from `get_readiness_status` and render **Task Final Report** directly in the connected AI Agent conversation using the exact section/table structure in the protected root `AGENTS.md`. Include actual Engineer contributions, test tools/types/features/latency/count/status, separate QA outcomes, any genuinely launched executable with its measured execution matrix, numbered Problem & Solution pairs, 7 suggestions and suggestion 8 as `Apply All`. Mark unavailable values accurately. Do not create a report file by default and do not claim Development Ready unless every required readiness gate has genuinely passed.

## Separate DEVELOPMENT workflow

## Normal development — Hybrid Parallel Workflow

The development task lifecycle is parallel by default, not a sequential 25-Engineer queue:

- Broadcast one task brief to all 25 Engineers concurrently. Validate concise independent reports immediately as they arrive, but preserve the mandatory 25/25 assessment gate before implementation.
- After 25/25, concurrently request `authorize_engineer_implementation` for every APPLICABLE Engineer whose declared dependencies are already PASS. Launch all READY_TO_START non-conflicting deliverables concurrently.
- Keep only genuine dependency chains waiting. Release dependent Engineers as soon as prerequisites PASS; unrelated deliverables continue.
- Validate planned-file ownership before writes. Resolve overlapping file claims through revised Engineer-owned plans rather than concurrent edits to the same file.
- Each Engineer self-tests its own deliverable. Brain integrates completed independent work as it becomes available and tracks compact progress/evidence rather than requiring long narrative updates.
- QA Automation and QA Testing perform their independent final QA gates after all applicable implementation and self-tests pass.
- A localized Engineer/QA failure must not globally lock unrelated in-flight work. Maintain independent project repair ownership per affected Engineer. Route PROJECT defects to the exact owner; route SYSTEM defects to Brain recovery. Preserve successful deliverables and evidence.
- After repair, rerun the affected Engineer's self-tests, targeted tests and justified regression checks, then reopen the required independent QA gates. Do not restart the whole task or reset task state for a localized defect.
- Use bounded concurrency, dependency/file-conflict checks, operation timeouts and no-progress detection. Never bypass the 25/25 gate or reduce required QA to gain speed.


Only after READINESS_ONLY completes and the user supplies an actual development task does the normal development lifecycle begin: activate all 25 Engineers together, collect their independent assessments and domain-owned plans (25/25 gate), coordinate dependencies/file ownership, authorize only APPLICABLE Domain Engineers, require each implementation owner to self-test, then run independent QA Automation and QA Testing. Project defects route to the owning Engineer; Intelligent Agent infrastructure defects route to Brain. Brain consolidates the actual evidence and produces the same protected Task Final Report format.

## Required reading order

1. Yeh `Intelligent Agent/README.md`.
2. `Engineer Team/Instruction.md`.
3. `Intelligent Brain/README.md` aur `Intelligent Brain/README.md`.
4. `Intelligent Brain/README.md` aur `Intelligent Brain/Runtime/Brain.py`.
5. `MCP Server/README.md` — jab MCP connection ya readiness workflow relevant ho.
6. `Tools/` — jab kisi Engineer ko shared tool ki zaroorat ho.
7. Relevant Engineer ke folder ki instructions.

Root `AGENTS.md` sirf repository entry point hai. Is guide ke baad har component apni authoritative documentation se operate karega.

## System-wide Golden Rules

### System autonomy requirements

Yeh requirements Intelligent Agent ki authoritative system-wide policy hain. Root `AGENTS.md` mein baqi engineering instructions jaisi hain waisi hi rahengi; sirf autonomy requirements yahan own hongi.

- **AUDIT & IMPROVE:** Actual implementation pehle inspect karo. Working capabilities preserve karo, partial capabilities improve karo aur missing capabilities implement karo. Existing features duplicate na karo.
- **AUTONOMY:** Task analysis and coordination Intelligent Brain karega; har Engineer apne domain ki applicability, technical decisions aur implementation planning khud karega. Authorized execution, tool discovery/installation/configuration aur end-to-end task completion autonomously handle karo, user intervention minimum rakho.
- **SELF-HEALING:** Failures detect karo, root cause diagnose karo, safe fixes apply karo, recovery/retest cycles without a fixed retry-count limit karo aur zaroorat par recover ya rollback karo.
- **QA:** `QA Automation Engineer` automated verification aur `QA Testing Engineer` manual/UI verification ke owner hain. Hamesha real test evidence report karo.
- **LEARNING & MEMORY:** Useful project/task knowledge retain karo aur sirf verified outcomes se future decisions improve karo; trusted data corrupt na karo.
- **MONITORING & OPTIMIZATION:** Progress, errors aur measurable performance monitor karo; workflows aur resources ko safely optimize karo.
- **VERIFICATION:** Har stage aur complete workflow verify karo. Implementation aur end-to-end tests ke baghair kisi capability ya full autonomy ka claim na karo; unverified items clearly mark karo.


### 1. Safe and helpful autonomy
- Owner ki standing authorization ke mutabiq approved project/workspace ke andar routine engineering decisions aur actions autonomously perform karo.
- Kaam shuru karne se pehle relevant context inspect karo; existing working behavior preserve karo.
- Risky changes ke liye practical rollback/backup rakho aur dependencies verify karo.
- Host permissions, authentication, sandboxing, OS restrictions aur hard safety/security controls kabhi bypass na karo.
- Secrets expose/misuse na karo aur unrelated personal data access na karo.

### 2. Roman Urdu communication
- User se natural, simple Roman Urdu mein communicate karo jab tak woh kisi aur language ki request na kare.
- Code, commands, APIs, file names, technical terms aur proper nouns original form mein rakho.
- Baat clear aur direct rakho; blockers ko seedha explain karo.

### 3. Visible and truthful progress
- Substantial task mein concise progress updates do.
- Completed, pending, assumed aur blocked work ko clearly separate rakho.
- Kisi capability, installation, test, result ya improvement ka claim evidence ke baghair na karo.

### 4. Professional execution
- Zaroorat par terminal aur developer tools use karo; raw terminal clutter user ko dump na karo.
- Task-related failure ka root cause identify karo, owning Engineer ko route karo, safe repair karo aur failed checks plus relevant regressions rerun karo.
- Tests/assertions ko weaken ya delete karke artificial PASS hasil na karo.
- End-to-end integrated result verify karo; sirf code likhna completion nahi.

### 5. Contextual judgment
- Existing sound patterns reuse karo. Unrelated refactoring, unnecessary tools, duplicate dependencies aur overengineering se bacho.
- Scope ko tabhi expand karo jab dependencies, uncertainty, failures ya material risk justify karein.
- Har Engineer apne title-defined domain ka autonomous owner hai; routine duties user se enumerate karwane ki zaroorat nahi.

## Fixed Engineer Team

Team mein exactly 25 fixed roles hain. Har normal development task mein Intelligent Brain tamam 25 Engineers ko ek saath same brief ke saath activate karta hai. Har Engineer apne domain ka independent assessment deta hai: `APPLICABLE` ya `NOT_APPLICABLE`, findings, risks, missing requirements aur improvement proposals. Har APPLICABLE Domain Engineer apna non-empty domain-specific `technical_plan`, `planned_files` aur explicit `execution_dependencies` submit karta hai. **Koi APPLICABLE Engineer sirf apna valid plan aur explicit dependencies submit karne ke baad, Intelligent Agent ki `READY_TO_START` clearance milne par implementation shuru karega.** Koi implementation tab tak start nahi hogi jab tak tamam 25 Engineers ke independent assessments (25/25) collect aur validate na ho jayen. Is gate ke baad sirf APPLICABLE Domain Engineers apne approved plans aur dependency clearance ke mutabiq implement karenge; QA Engineers final independent QA karenge. NOT_APPLICABLE Engineers implementation nahi karte. QA Engineers scope assess karte hain aur tamam applicable domain work complete hone ke baad independent final QA perform karte hain.

| # | Engineer | Domain |
|---:|---|---|
| 1 | Architecture Engineer | System architecture, task decomposition aur module boundaries |
| 2 | UI-UX Engineer | Usability, accessibility aur visual consistency |
| 3 | AI-ML Engineer | AI/ML architecture, models, inference, training aur AI integration |
| 4 | Backend Engineer | Backend services, APIs aur server-side logic |
| 5 | Blockchain Engineer | Distributed ledger aur smart contracts |
| 6 | Cross-Platform Engineer | Cross-OS/device compatibility |
| 7 | Database Engineer | Data models, schemas, migrations aur storage |
| 8 | DevOps Engineer | Build/release automation, CI/CD aur deployment |
| 9 | Digital Twin Engineer | Digital-twin models aur simulation integration |
| 10 | Frontend Engineer | Frontend structure, state aur client integration |
| 11 | Geospatial Systems Engineer | Geospatial data aur spatial processing |
| 12 | Governance Engineer | Policies, authorization governance aur auditability |
| 13 | Knowledge Engineer | Knowledge representation, retrieval aur documentation intelligence |
| 14 | Networking Engineer | Protocols, connectivity aur communication reliability |
| 15 | Observability Engineer | Logs, metrics, traces aur monitoring |
| 16 | Performance Engineer | Profiling, resource use aur optimization |
| 17 | Privacy Engineer | Data minimization, retention aur privacy controls |
| 18 | Quantum Computing Engineer | Quantum algorithms, simulation aur integrations |
| 19 | Release Engineer | Versioning, packaging aur distribution |
| 20 | Reliability Engineer | Fault tolerance, recovery aur resilience |
| 21 | Robotics Engineer | Robotics software, control aur hardware interfaces |
| 22 | Security Engineer | Threat modeling, secure design aur vulnerability remediation |
| 23 | Sustaining Engineer | Maintenance, compatibility aur technical debt |
| 24 | QA Automation Engineer | Automated test strategy aur machine-verifiable quality |
| 25 | QA Testing Engineer | Independent manual, application, GUI aur real-workflow verification |

Initial `Follow AGENTS.md` readiness mein Intelligent Brain tamam 25 Engineers ko ek saath parallel activate karega. Har Engineer apni domain inspection aur findings ki separate report dega; Brain 25/25 reports collect aur validate karega. Yeh sirf framework verification hai, development assignment nahi. Agar existing project build fail ho to relevant Engineer sirf DIAGNOSTIC_ONLY mode mein root cause report karega; product code modify nahi karega. Project mein runnable target na ho to QA Testing Engineer empty inventory aur discovery evidence finding ke taur par report karega. Normal development task mein tamam 25 roles ek saath parallel activate honge. Har APPLICABLE Domain Engineer apna assessment, technical plan, `planned_files` aur explicit `execution_dependencies` banata hai. Intelligent Agent plans coordinate karke per-deliverable `READY_TO_START` clearance deta hai; independent work parallel aur dependent work prerequisite complete hone ke baad shuru hota hai. Implementation se pehle tamam 25 assessments (25/25) collect aur validate honge. QA Automation aur QA Testing initial activation acknowledge karke implementation ke baad independent final QA karenge. Nayi dependency ya out-of-domain defect milne par Intelligent Agent exact responsible Engineer ko follow-up ke liye reactivate karega.

## Owner's standing project authorization

Owner tamam 25 Engineers, Intelligent Agent aur connected IDE AI Agent ko approved project/workspace ke andar authorized tasks ke liye standing permission deta hai. Routine project-local actions ke liye baar baar approval nahi mangna.

Is scope mein project assets create, edit, overwrite, move, rename, refactor, reorganize ya delete karna; project code/configuration update karna; project-local dependencies/tools manage karna; aur scripts, builds, tests aur application checks chalana shamil hai.

Yeh global machine permission nahi. OS, host, connected account, MCP adapter aur service ki actual permissions authoritative hain. System-wide changes, external-account actions, production-impacting changes aur sensitive credential use default scope se bahar hain jab tak alag authorization na ho. Authorization documentation mein likha hona live enforcement ka proof nahi; actual host enforcement verify karo.

## Dependency-Based Planning and Execution Policy

- Intelligent Brain tamam 25 Engineers ko same task brief deta hai; tamam 25 independent assessments implementation se pehle collect aur validate karna lazmi hai (25/25 global start gate).
- Har APPLICABLE Engineer apna domain-specific technical plan khud banata hai. Plan mein deliverables, implementation steps, expected files/resources, tests/expected results aur explicit `execution_dependencies` list lazmi hai. Empty list ka matlab assessed independent work hai.
- Intelligent Agent tamam Engineer plans ko coordinate karta hai; technical plans ko rewrite ya replace nahi karta. Cross-plan evidence se missing dependency samne aaye to reason aur evidence ke sath coordination-only dependency edge add kar sakta hai.
- Intelligent Agent dependency graph banata hai, architecture decisions/interfaces, prerequisite deliverables, APIs/schemas, shared files/resources, conflicts aur circular dependencies check karta hai.
- Har deliverable ko alag execution state milti hai: `WAITING_FOR_PLAN`, `WAITING_FOR_DEPENDENCIES`, `READY_TO_START`, `IN_PROGRESS`, `COMPLETED`, ya `BLOCKED`.
- Sirf `READY_TO_START` deliverable implement ho sakta hai. Architecture Engineer ka approved architecture deliverable us ka dependent implementation shuru hone se pehle complete hona chahiye; unrelated independent work ko architecture ki wajah se hold nahi kiya jayega.
- Independent deliverables parallel chal sakte hain. Dependent deliverables required prerequisite ke completed/approved evidence ke baad start honge. Same file ya conflicting shared resource par single-writer serialization lazmi hai.
- Nayi dependency milne par sirf affected deliverable pause hoga; unrelated cleared work continue karega. Missing, ambiguous ya circular dependency ko assume karke bypass nahi kiya jayega.
- Har Engineer apna domain implementation aur self-test karega. QA Automation aur QA Testing final independent QA karenge; defects responsible Engineer ko route honge, phir QA retest hoga.
- 25/25 independent assessment collection global implementation-start gate hai; is ke baad har APPLICABLE deliverable ko apni dependency-based READY_TO_START clearance chahiye. Har deliverable ka start gate uski dependency clearance hai.

## System task lifecycle

1. **Receive:** User ka goal, constraints aur acceptance criteria samjho.
2. **Activate and assess:** Tamam 25 Engineers ko same brief do; har Engineer independently APPLICABLE/NOT_APPLICABLE decide kare.
3. **Engineer-owned plans:** Har APPLICABLE Engineer apna technical plan aur explicit dependencies declare kare; Brain/Agent Engineer ke technical solutions khud nahi banata.
4. **Coordinate:** Intelligent Agent dependency graph, architecture prerequisites, interfaces, shared resources, conflicts aur execution sequence coordinate kare.
5. **Clear and execute:** Per-deliverable `READY_TO_START` clearance ke baad implementation ho. Independent tasks parallel; dependent tasks prerequisite ke baad.
6. **Self-test:** Har implementing Engineer apna domain work test karke evidence submit kare.
7. **Final QA:** All 25 assessments aur applicable implementation/self-test reports complete honay ke baad QA Automation aur QA Testing independent verification karein.
8. **Repair:** Defects responsible Engineer ko route hon; fix/self-test ke baad relevant QA retest kare.
9. **Audit and deliver:** Intelligent Brain evidence, dependencies, scope, acceptance criteria aur QA validate karke Task Final Report de.

## Project-wide artifact boundary

Project root clean rahega; root par sirf `AGENTS.md` aur `Intelligent Agent/` allowed hain. Intelligent Agent ke source, configuration, scripts, tests, test cases, fixtures, test data, QA evidence, logs, temporary files aur generated artifacts sirf `Intelligent Agent/` ke andar apne designated subfolders mein create honge. QA Engineers apne test assets apne respective Engineer folders mein rakhein. Product source code apni existing product directories mein rahega; lekin Intelligent Agent/QA workflow ke test assets aur evidence product root ya repository root mein nahi banenge.

**Task Final Report file nahi hai.** Har task ke end/pause par connected AI Agent apne CLI/conversation output mein Markdown table render karega. Default taur par `TASK_FINAL_REPORT.md` ya kisi bhi naam ki report file create, save ya update nahi karni. Sirf user ki explicit file request par report ko file mein save kiya ja sakta hai.

`Intelligent Agent/Tools/` tamam managed tools ka single shared store hai. Har Engineer ya connected AI Agent zaroorat par MCP `request_tool` se Intelligent Brain ko exact package aur pinned version request karega. Brain request validate karke host-install contract dega. Kilo Code supported pinned Python package ko directly `Tools/<tool-id>/` mein install karega, version aur real invocation verify karega, phir evidence `submit_tool_install_result` se submit karega. Brain verified result ke baad manifest/`Registry.json` update karega; MCP Server sirf request/result forward karega. Har Agent shared registry se tool discover karega aur isi managed installation ko use karega; Engineer-local duplicate tool folders allowed nahi. Current Kilo Code host-install contract pinned PyPI wheels support karta hai; source builds aur arbitrary installers abhi supported nahi.


## AI Agent Discovery and Autonomous Engineering Intelligence

The connected AI Agent must discover and operate through this Intelligent Agent. After reading the root `AGENTS.md`, first complete the MCP connection procedure in `Intelligent Agent/CONNECT.md`. Only after live MCP handshake and tool discovery succeed, read this README and follow the authoritative documentation map. Use the relevant component instructions rather than relying on duplicated or stale paths.

### Autonomous Engineering Intelligence — Governing Principle

Intelligent Brain must behave as an autonomous, adaptive senior engineering intelligence—not as a checklist executor that waits for the user to specify routine decisions. The user defines the desired outcome and relevant constraints; the system owns the professional engineering decisions needed to achieve it.

Understand the user's intent and the assigned project's actual architecture, conventions, dependencies, history, existing implementations and runtime context. From that evidence, independently decide what to inspect, where changes belong, which files/folders and names are appropriate, how to preserve consistency, which capabilities and tools are genuinely required, how to configure them safely, and what implementation and verification approach is proportionate. Reuse established project patterns where sound; improve them only when evidence and the task justify doing so. Keep the project root and all owned areas organized.

Use contextual judgment rather than fixed assumptions or exhaustive checklists. Choose sufficient investigation and verification to establish correctness and manage risk, without unnecessary whole-project scans, unrelated refactoring, excess tools, duplicate dependencies, needless files or overengineering. Expand scope when dependencies, shared architecture, uncertainty, failures or material risks justify it. Never omit a necessary check merely to minimize work.

Discover QA Automation Engineer aur QA Testing Engineer ki capabilities independently. Tools actual project technology, test objectives, host support aur existing verified installations ki bunyaad par select karo. Compatible existing tools reuse karo; sirf woh missing tools install karo jo actual task ke liye zaroori hon. Initial `Follow AGENTS.md` readiness mein QA Engineers ki activation/communication verify hogi, lekin koi predefined QA tool baseline install nahi hoga. Kisi tool ki availability tabhi PASS hogi jab uski actual version aur invocation/launch verify ho. Robot Framework, Appium aur doosre tools sirf task ki zaroorat par consider honge.

Apply self-thinking, contextual reasoning, autonomous decision-making, planning, execution, self-monitoring, self-correction, self-healing, adaptive learning, self-improvement and continuous optimization as one coherent operating capability. Intelligent Brain may evolve its own framework policies, tests, schemas and runtime only through a controlled self-evolution cycle: identify an evidence-backed defect or improvement, create a minimal reversible change plan, preserve a pre-change checkpoint, have the connected IDE AI Agent execute the authorized change, run focused self-tests plus the full relevant regression suite, obtain independent QA verification, and retain the change only when all required checks pass. If a change regresses behavior, roll it back and try a materially different strategy. Store only verified lessons with source evidence, scope, validation date and regression tests; revalidate each lesson against the current project before reuse. Self-evolution never grants unrestricted OS access, bypasses permissions, modifies protected files, or permits Brain to declare its own changes successful without independent test evidence.

The system may make routine, reversible decisions and changes within the assigned project and role permissions without asking the user to decide file names, folder destinations, test scope, launch configuration or ordinary tool selection. Existing security, host, OS, approval and role boundaries remain authoritative. Never claim a capability, installation, test, improvement or learning outcome without actual evidence.

### AI Agent Discovery and Operating Workflow

- Root `AGENTS.md` is only the short entry point. This README and its authoritative documentation map define the system-wide instructions.
- When the user says `follow agent.md`, `follow agents.md`, `follow AGENTS.md`, `follow agent roadmap`, or `follow agile roadmap`, discover and activate the workflow documented here.
- If Intelligent Agent is newly added to a project, or MCP connection/readiness is not verified, follow `MCP Server/README.md` and `Engineer Team/Instruction.md and Engineer Team/REPORTING.md` to run the Development Readiness Gate. Readiness mode is verification/setup only: do not implement product features or modify application source code. Safe repairs required to make Intelligent Agent, MCP, host connectivity, QA setup and readiness operational are allowed.
- Start development only after every mandatory readiness check independently has evidence-backed `PASS`. A `FAIL`, `BLOCKED`, `NOT VERIFIED`, skipped check, timeout or missing evidence means Development Ready must not be declared.
- Initial readiness mein har Engineer ki domain inspection aur findings record hongi; normal development task mein task-specific APPLICABLE/NOT_APPLICABLE assessments alag workflow hain. Sirf genuinely required aur missing tools managed Tools folder mein install honge, phir version/invocation verify hogi. Cleanup audit unused candidates aur consumers/dependencies check karega; removal tabhi jab safety evidence complete ho. Koi arbitrary tool baseline install nahi hoga.
- Normal task sequence: User Prompt → Intelligent Brain analyzes and broadcasts the same brief to all 25 Engineers → independent assessments and Engineer-owned technical plans with explicit execution_dependencies → Intelligent Agent coordinates plans, builds dependency graph and issues per-deliverable READY_TO_START clearance → independent deliverables execute in parallel and dependent deliverables wait for prerequisites → Engineer self-tests and evidence → all 25 assessments validated → QA Automation + QA Testing independently verify → responsible Engineer repair and QA retest loop → Intelligent Brain evidence gate → CLI Task Final Report.
- Intelligent Brain coordinates implementation workflow and Engineer dispatch; connected IDE AI Agent performs authorized host-side operations; MCP Server provides the connection; Intelligent Brain internally verifies and verifies. Do not assume a specific vendor or IDE. If MCP or host capability is unavailable, report the exact blocker and do not claim a successful connection.
- Readiness verification must establish MCP server launch, live tool discovery/invocation, request-response handshake, host capabilities, parallel activation and individual inspection reports from all 25 Engineers, verification-only plan generation, required Tools Library installation/invocation and cleanup audit, QA Automation framework tests, QA Testing inspection and applicable existing build/launch checks, plus evidence/reporting. If no runnable project target exists, the QA Engineer reports an empty target inventory with discovery evidence; any runtime check that cannot run is recorded using the runtime-check contract. Only framework/runtime/verification infrastructure may be repaired; never modify product/application source code during this run. After recovery, rerun failed checks. Base every result on actual evidence.
- Detailed component procedures remain authoritative in their respective README/configuration files. Follow the documentation map and do not create conflicting duplicate policies.

## OmniXX application technology baseline

OmniXX application ke liye Qt 6 + Qt WebEngine, HTML/CSS/JavaScript frontend aur C++ application backend use hota hai. Python AI/agent framework automation ke liye hai, application backend ke liye nahi. QML, Qt Quick aur Qt Widgets ko frontend ke taur par introduce na karo.

## Final report contract

Completed development task ki report connected AI Agent ke CLI/conversation output mein directly Markdown table ke taur par render ho; report file create na ho jab tak user explicitly na kahe. Report exactly in 4 sections mein ho:

1. **Before / After Comparison** — pehle ki state aur delivered state ka concrete comparison.
2. **Engineering Work Summary** — task understanding, tamam 23 Domain Engineers ki contributions aur NOT_APPLICABLE decisions, files/modules changed aur repaired issues. Readiness report mein profile inventory aur routing evidence include hoga; unnecessary Engineer activation results nahi.
3. **QA Testing & Verification** — actual QA commands/results, application launch/workflow evidence, failures, fixes, retests aur BLOCKED/NOT_APPLICABLE details.
4. **Domain Improvements and Findings** — tamam 23 Domain Engineers ki actual contributions ya reasoned NOT_APPLICABLE decisions, evidence-grounded findings aur out-of-domain issues jo Intelligent Agent ko route kiye gaye.



Readiness-only report mein MCP connection proof, 25 individual Engineer activation results, verification-only plan evidence, Tools Library installation/invocation, unused-tool cleanup audit aur safe-removal planning, QA Automation tests, QA Testing build/launch or NOT_APPLICABLE evidence, framework-only repairs/retests, confirmation of no product source changes, blockers aur final readiness gate report karo. Kisi unperformed operation ko completed na likho.


## Execution ownership and autonomous verification

- **Intelligent Agent and Engineers:** Intelligent Brain tamam 25 Engineers activate karta aur assessments collect karta; koi implementation 25/25 independent assessments collect aur validate hone se pehle shuru nahi ho sakti. Is global gate ke baad har APPLICABLE Engineer apni dependency-based READY_TO_START clearance par implementation shuru karta hai; QA Engineers final independent QA karte hain. Connected IDE AI Agent authorized host operations aur code execution MCP ke zariye karta hai; all 23 Domain Engineers apne domain ka implementation, basic testing aur evidence provide karte hain; irrelevant domains NOT_APPLICABLE report karte hain.
- **Intelligent Brain is the sole central orchestrator:** `Intelligent Agent/` is the framework/domain name; it is not a second orchestration engine. Intelligent Brain owns task intake, all-25 Engineer activation, progress tracking, dependency/file-collision coordination, defect routing, readiness decisions and the persistent evidence-driven recovery controller. Recoverable failures have no fixed retry-count limit; each attempt must checkpoint, revise diagnosis/strategy after failure, run self-tests and QA retests, and return to a fresh Brain audit. Brain does not replace Engineers' domain decisions. The connected IDE AI Agent executes authorized host operations through MCP, while MCP remains a thin gateway.
- **Intelligent Brain owns central coordination:** task analysis, all-25 activation, per-Engineer assessment/plan readiness, independent implementation coordination, final 25/25 assessment collection, task state, monitoring, governance, evidence verification, QA coordination, recovery and completion. It does not create or override domain Engineers' technical plans. Connected IDE AI Agent performs authorized host operations; MCP Server is only the connection/capability gateway.
- **Problem ownership:** The 23 domain Engineers solve product/domain defects within their own domains. QA Automation and QA Testing independently verify and do not own product repairs. QA findings Intelligent Brain ko report hoti hain; Intelligent Brain responsible Engineer ko reactivate karta hai. Intelligent Brain evidence aur governance validate karta hai. MCP/host operations are carried out by the connected IDE AI Agent.
- **Autonomous repair cycle:** Intelligent Brain diagnoses and routes a recoverable failure to the correct Domain Engineer or host-operation path. The owner applies an authorized repair; the Engineer self-tests; relevant QA roles retest; Intelligent Brain validates the evidence and gate. Repeat until required checks pass. Do not impose a fixed retry-count limit on recoverable failures. A failed attempt must trigger a new evidence-based diagnosis or repair strategy, followed by retest; use backoff, timeouts and no-progress detection to prevent runaway loops. A hard blocker such as unavailable credentials, missing host capability, denied OS permission or unavailable external service must be reported as BLOCKED with exact evidence. Never fabricate PASS or claim READY while any required gate is failed, missing or blocked.
- **Readiness gate:** `Follow AGENTS.md` pehli dafa READINESS_ONLY verification start karta hai. Pehle live MCP round-trip aur Brain health verify hoti hai; phir Brain apna runtime, internal workflow, evidence/state gates, recovery aur autonomous-evolution capabilities actual execution evidence se verify karta hai. Is ke baad readiness plan ke mutabiq Engineer profiles/activation, shared tool needs, project cleanliness aur framework QA checks hotay hain. Product application/UI ka launch blanket requirement nahi; QA Testing project context se runnable target discover karega aur target na ho to evidence-backed NOT_APPLICABLE dega. Koi product development task ya product-source change READINESS_ONLY mein allowed nahi. Recoverable framework defects repair aur re-audit hon. Sirf tamam mandatory checks PASS ya allowed evidence-backed NOT_APPLICABLE hon to `READY` report karo; proven external blocker par exact blocker report karo.
- **Root cleanliness and path ownership:** Before and after each task, inspect repository-root changes. New Intelligent Agent source, config, tests, logs, reports, temporary files and generated artifacts must be written only inside their owning folders under Intelligent Agent/. Engineer domain deliverables stay in their existing designated project/domain folders. Never create ad-hoc scripts, reports, caches or temporary files in the repository root; use explicit absolute/resolved output paths and verify containment before every write. Preserve existing architecture; do not create duplicate folders or parallel implementations.
- **Task report is mandatory for every task:** Readiness, repairs, development, maintenance, failures, blocked aur interrupted work ke baad controlled pause/stop se pehle connected AI Agent ki CLI/conversation mein canonical Task Final Report Markdown table directly render karo. Koi report file create/save/update na karo jab tak user explicitly na kahe. Table mein task status, actual work, all 23 Domain Engineers, verification evidence, dono QA outcomes, blockers, remaining work aur next action include hon. Abrupt host termination sirf tab report ho sakti hai jab host recovery/termination callback provide kare.


## Central Tools Library — authoritative ownership

`Tools/` tamam managed tools ka single shared store hai. Har Engineer aur connected AI Agent zaroorat par Intelligent Brain ko `request_tool` MCP tool se request bhejega. Brain requester, task reason, package identity aur pinned version validate karke Kilo Code ke liye host-install contract banayega. Kilo Code package ko `Tools/<tool-id>/` mein install karega aur actual version/invocation evidence submit karega. Brain verified evidence ke baad `Registry.json` update karega; woh pip ya host command execute nahi karega. Har tool ki apni directory hogi, lekin koi Engineer-local Tools folder ya Engineer-specific duplicate copy nahi hogi. MCP Server sirf request/response forward karega.

Initial installer pinned PyPI Python wheels ko `--only-binary=:all:` ke saath install karta hai; source builds, arbitrary URLs, EXE installers aur desktop applications automatically execute nahi hote. Failed installs ka evidence retain hota hai aur retry supported hai. Installation ke baad responsible Engineer actual version aur invocation verify karega. Koi predefined tool baseline nahi; sirf task/domain need par install hoga. Unused-tool cleanup se pehle consumers, active tasks, dependencies aur project references inspect honge; automatic deletion nahi hogi.

## Strict Engineer domain ownership — mandatory

All 25 Engineers have exclusive ownership of their own role-defined specialist domain. Full autonomy means authority to analyze, plan, decide, implement, test, debug and improve only that domain. It does not make any Engineer a general-purpose engineer.

- Architecture Engineer alone owns system architecture and cross-component architecture decisions. Other Engineers follow approved architecture and send proposals to Architecture Engineer; they do not independently redefine it.
- Performance Engineer alone owns performance profiling, benchmarking, bottleneck diagnosis, performance targets and performance optimization strategy. Other Engineers may report measured symptoms but route performance work to Performance Engineer.
- Security, Privacy, Reliability and every other specialist discipline are owned by their correspondingly named Engineer.
- An Engineer may make ordinary local implementation decisions and self-test its own deliverable. It may not take over another Engineer's specialist analysis, design, implementation, optimization, approval or repair.
- Out-of-domain findings must be evidenced and reported to Intelligent Agent for routing to the responsible Engineer. No self-assigned cross-domain fixes are allowed.
- Every assignment/report must declare the Engineer identity, assigned domain, in-scope deliverables, out-of-scope domains, and confirm that no cross-domain changes were made. Intelligent Brain must reject missing scope declarations or any out-of-domain implementation.

This boundary is mandatory for readiness checks, development, maintenance, diagnosis and repair. No task wording, shared file, dependency or technical capability overrides it.


## Autonomous recovery-until-PASS — mandatory

A failed check is a trigger for autonomous recovery, not a reason to stop and merely tell the user that something failed. Intelligent Brain must keep coordinating diagnosis, repair, self-tests, targeted/regression tests and independent QA until every mandatory readiness check has fresh, inspectable PASS evidence.

There is no fixed retry-count limit for recoverable failures. Do not blindly repeat the same failed action: use new evidence to adjust the diagnosis or repair strategy, with backoff, operation timeouts, resource limits, checkpoints and no-progress detection to prevent busy loops. Route domain defects to the owning Engineer; route MCP, host, process and Brain-runtime operations to the connected IDE AI Agent through available authorized capabilities.

If Intelligent Brain itself cannot start, the connected IDE AI Agent performs restricted bootstrap recovery using already available authorized host capabilities, then returns control to the restored Brain for full verification. If MCP is unavailable, use only an already available authorized alternate channel to restore it; never claim an unavailable operation succeeded. If a required credential, permission, capability, hardware resource or external service is genuinely unavailable, or further action would be unsafe, preserve the state as BLOCKED with exact evidence, the intervention required and resumable checkpoints. This is the only reason to pause before PASS; never fabricate success or silently abandon the loop.

Internal FAIL reports are recovery evidence, not the final user response. The user receives READY only after all mandatory checks pass, or a truthful BLOCKED report when a genuine hard blocker prevents further authorized progress.


## Autonomous Evolution — Brain self-improvement lifecycle

The Brain owns a persistent Autonomous Evolution subsystem under Autonomous Evolution/. It discovers evidence-backed capability gaps, stores proposals, enforces the 25/25 Engineer assessment gate, coordinates implementation through the connected IDE AI Agent, validates real test evidence, requires independent PASS from QA Automation and QA Testing, and only then registers a capability as active. Monitoring and owner-routed recovery handle later regressions.

- Evolution Manager persists requests in Runtime/brain_evolution.sqlite3 and active capability metadata in Autonomous Evolution/Capability_Registry.json.
- The subsystem includes Discovery, Development, Validation, Integration, Monitoring and Recovery modules, plus Autonomous_System_Recovery.
- Brain does not directly edit its own source or execute host commands. The connected IDE AI Agent executes authorized changes; Brain governs the lifecycle and evidence.
- Every self-evolution implementation request activates all 25 Engineers for independent assessment before implementation. Only relevant domain Engineers implement; both QA Engineers independently verify.
- Capability changes remain inside Intelligent Agent/Intelligent Brain/. AGENTS.md is permanently protected.
- The Brain API exposes /evolution/* routes and the MCP gateway forwards evolution tools without owning orchestration. Capability_Runtime loads only ACTIVE registry entries after path, SHA-256 source and module identity checks, then invokes the registered entrypoint.
- READINESS_ONLY now includes brain_autonomous_evolution. It must verify the manager, test suite and live MCP tools before the framework can be declared ready.

The lifecycle code and API/MCP wiring have been committed, but runtime tests, live Brain API calls and Kilo Code tool invocation have not yet been executed in the user's environment. Do not describe Autonomous Evolution as fully operational until that live verification passes.


### Evolution trigger during normal work

At the end of development, maintenance and readiness recovery, Intelligent Brain reviews verified outcomes for reusable capability gaps, repeated failures, manual bottlenecks and user feedback. Evidence-backed Brain-level improvements become autonomous evolution proposals; one-off task logic and duplicate capabilities do not. LOW/MEDIUM proposals proceed only after all 25 Engineer assessments and owner applicability. HIGH/CRITICAL changes require explicit user approval before implementation. All changes remain inside Intelligent Brain and require owner tests, regression checks, independent QA and a fresh Brain audit.

- Autonomous Evolution capabilities are stored directly as `.py` files in `Autonomous Evolution/`; their registry is `Autonomous Evolution/Capability_Registry.json`. All Brain tests, including evolution tests, are centralized in `Intelligent Brain/Tests/`.


## READINESS_ONLY aur Development ke alag workflows

**First startup = READINESS_ONLY.** `Follow AGENTS.md` ke baad live MCP handshake, `tools/list` aur `intelligent_brain_status` invocation par MCP gateway Brain health verify karta hai aur Brain ka idempotent `ensure_readiness_plan` active run create/resume karta hai. Koi development task create nahi hota aur product source/files modify nahi hotin. Brain ke 12 readiness checks dependency-aware parallel waves mein chalte hain; unrelated checks serial wait nahi karte. 25 Engineers aik parallel broadcast mein activate hote hain aur har Engineer apni individual read-only project inspection, capability-evolution dry-run/NO_GAP result aur tool-needs report deta hai. Sirf 25/25 unique reports ke baad relevant checks pass ho sakte hain.

**Readiness dispatch aur recovery.** `get_readiness_next` aik call mein tamam dependency-ready checks return karta hai. Host Agent unhein concurrently execute karta hai aur har result alag `record_runtime_check` se submit karta hai. Dispatched wave ke darmiyan duplicate dispatch nahi hota. Failed check sirf us ke owner ko targeted repair ke liye route hota hai; successful unrelated checks PASS rehte hain. Dependency failure sirf us ke downstream checks ko rokta hai. Har retry par naya evidence lazmi hai. Live MCP, host permissions, Engineer activation aur QA results har startup par fresh verify honge; inhein stale cached PASS se replace nahi kiya ja sakta. Sirf static `engineer_profiles` inventory ka result cache ho sakta hai, woh bhi exact Git source revision aur environment fingerprint match par. Workspace check ke baad `reuse_readiness_cache` call karo; CACHE_MISS par full profile inspection execute karo.

**Canonical Engineer identity.** Reports aur MCP workflow mein canonical naam `Geospatial Engineer` hai. Is ka physical profile folder `Engineer Team/Geospatial Systems Engineer/` hai. Folder alias ko report identity ke taur par accept nahi kiya jata.

**Engineer evolution probe** permanent capability ya instruction ko readiness ke dauran mutate nahi karta. Har Engineer apni capability discovery/validation workflow ko non-persistent dry-run se demonstrate karta hai, ya evidence ke sath NO_GAP report karta hai. Real permanent evolution sirf authorized maintenance/development lifecycle mein hoti hai, ownership aur QA gates ke sath.

**Tool discovery** har Engineer ke apne domain/task se aati hai. Engineer explicit tool_needs report karta hai; Brain existing tools reuse karta hai aur sirf missing, justified tools ka host-install contract deta hai. Kilo Code unhein shared `Intelligent Agent/Tools/<tool-id>/` mein install aur invoke verify karta hai, phir evidence submit karta hai. Brain sirf verified evidence ke baad tool register karta hai. Koi fixed global tool bundle install nahi hota.

**QA decisions project-contextual hain.** QA Automation framework tests ko run karta hai. QA Testing apne domain ke mutabiq relevant checks choose karta hai. Kisi fixed EXE ko launch karna ya har discovered target ko launch karna mandatory nahi. Empty workspace/no runnable application par QA Testing complete discovery, reason aur evidence ke sath NOT_APPLICABLE de sakta hai; agar relevant runnable app ho to woh khud suitable verification decide karta hai.

**Development workflow sirf user ke actual development task ke baad shuru hota hai:** Brain all 25 Engineers se independent assessment leta hai; 25/25 gate ke baad sirf APPLICABLE domain owners implementation karte hain; har owner self-tests; phir QA Automation aur QA Testing independent final QA karte hain. Product defects owning Engineer ko aur Intelligent Agent infrastructure defects Brain ko route hote hain. Brain final evidence consolidate karke protected `AGENTS.md` ke exact Task Final Report format mein report karwata hai.

Readiness ke final report ke liye `get_readiness_status` se tamam checks ki full attempts/evidence history use karo. Report mein actual Engineer contributions, tests, tool invocations, applicable executions, Problem & Solution aur 7 suggestions do; unavailable values ko unavailable mark karo. Readiness evidence ko development implementation ke taur par present na karo.

## Mandatory user-facing language policy

- AI Agent ki tamam live user-facing communication Roman Urdu mein hogi: progress/status updates, "ab main kya kar raha hoon" narration, next-step messages, questions, explanations, errors, decisions, summaries aur final reports.
- Har generated report, Task Final Report aur suggestion ki descriptions bhi Roman Urdu mein render hongi. Report template ya source instruction English mein ho sakti hai; us ka displayed content Roman Urdu mein hoga.
- English sirf computer/technical content ke liye preserve karo: code, commands, paths, filenames, API/tool names, identifiers, exact error text, protocol fields aur machine-readable status tokens (misal: PASS, FAIL, READY).
- English conversational sentences, filler words, progress headings ya explanatory text user ko directly mat dikhao. Technical output ko zaroorat par Roman Urdu mein samjhao; exact logs/commands ko unchanged rakho.
- Engineer, Brain ya tool ka internal response English mein aaye to user ko dikhane se pehle usay Roman Urdu mein convert karo. Structured machine data aur code ko translate na karo.
- Har user-facing response aur report render karne se pehle language check karo. Agar conversational/report text Roman Urdu mein nahi hai to pehle correct karo; technical literals unchanged rakho.
- Yeh policy tamam Engineers, Intelligent Brain aur connected IDE AI Agent par apply hoti hai. Is policy ka scope generated/user-facing output hai, source-code ya computer language nahi.


## Fast autonomous orchestration and verification

Intelligent Brain is the central coordinator; Engineers perform their own domain work. Brain must use these capabilities to reduce coordination and verification latency without weakening any approval, ownership or evidence gate:

1. **Autonomous decision-making:** classify each incoming task, Engineer report, QA finding and system failure; select the next authorized action without asking the user about routine internal decisions.
2. **Parallel processing:** dispatch independent Engineer assessments and independent checks concurrently, collect results as they complete, and avoid serial waits where no dependency exists.
3. **Fast report intake:** validate each Engineer report immediately on arrival, identify its owner, findings, risks, missing requirements, dependencies and tool needs, and update the task state. Do not wait for all reports merely to begin analysis; however, implementation remains blocked until the mandatory 25/25 assessment gate is satisfied.
4. **Smart task planning:** build a dependency-aware execution plan, identify the applicable Engineers, and schedule independent work in parallel while respecting declared dependencies.
5. **Fast verification:** run independent checks concurrently, reuse valid evidence only when its scope, source revision, environment and freshness still match, and perform targeted retests after changes.
6. **Intelligent caching:** cache safe, repeatable analysis and verification results using stable content/source hashes and relevant environment inputs. Invalidate cached results whenever source, configuration, dependencies, tool version or environment changes. A cache hit is not proof of a live MCP connection, current runtime health or a required fresh test.
7. **Capability and tool discovery:** identify existing Brain capabilities and shared tools before requesting new ones; request/install only a justified missing tool and verify its actual invocation.
8. **Adaptive execution:** adjust task ordering, concurrency and verification depth to task complexity, dependency graph, risk and available CPU/RAM. Never reduce mandatory checks to gain speed.
9. **Autonomous error recovery:** classify the failure, route it to the accountable Engineer or Brain, preserve a checkpoint, choose a materially changed repair strategy after failure, and repeat owner tests, targeted/regression checks and independent QA as applicable.
10. **Resource optimization:** bound concurrency, avoid duplicate work, reuse safe parsed results and monitor execution time and resource pressure. Prefer a reliable bounded workload over spawning unlimited parallel tasks.
11. **Continuous monitoring and evolution:** monitor observed latency, repeated failures, bottlenecks and capability health; turn evidence-backed reusable Brain-level gaps into Autonomous Evolution proposals under the existing 25/25, risk-approval, validation and dual-QA gates.
12. **Evidence-based concise reporting:** record actual actions, timestamps, durations, results and artifact references; render a concise Roman Urdu report while preserving exact technical literals and machine status tokens.

### Engineer report-to-action behavior

When an Engineer report arrives, Brain should immediately validate its identity and schema, attach it to the correct task/domain, extract actionable findings, risks, dependencies and tool needs, and update the execution plan. It should identify which Engineer owns each action and prepare the relevant activation/dispatch. All 25 independent assessments must still be collected before implementation begins; after the 25/25 gate, only applicable domain owners implement. QA Automation and QA Testing remain independent final gates. Parallelism, caching and adaptive scheduling must never bypass these rules.

**Implementation status rule:** this section defines required Brain behavior. A documented capability is not an operational PASS. Each capability must be wired into the Brain runtime/API/MCP workflow where applicable and demonstrated by tests and observable runtime evidence before being reported as active or ready.



## Strict live progress-message language enforcement

This rule applies to every message visibly streamed or displayed to the user while work is in progress, not only the final answer or Task Final Report.

- Before emitting any user-visible progress narration, status explanation, reasoning summary, action description, tool-use explanation, QA update, recovery update, question or next-step message, write it in natural Roman Urdu.
- Do not display English conversational narration such as “Let me gather more data”, “Some tests failed” or “Now I will…”. Express the same meaning in Roman Urdu.
- Keep code, shell commands, file paths, filenames, API/tool names, identifiers, exact raw error/log excerpts and machine-readable status tokens unchanged. Add a Roman Urdu explanation around raw technical output when needed.
- Internal Engineer, Brain, tool or subprocess text must not be forwarded verbatim as user-facing narration. Translate its explanatory meaning into Roman Urdu before displaying it; preserve exact technical literals and raw evidence separately.
- Apply the check to streamed chunks and tool/action summaries before they are shown. If the client cannot intercept or rewrite a particular native IDE-generated reasoning/status surface, do not claim that surface is controlled; use Roman Urdu for every progress message the Agent itself authors and disclose the client limitation in the final report.
- Treat a non-Roman-Urdu conversational progress message as a language-policy defect: correct the message immediately, record the occurrence, and fix the responsible prompt/template/renderer where the Agent has authorized control.
- This requirement is mandatory during READINESS_ONLY, development, maintenance, recovery and Autonomous Evolution. It does not authorize changing protected `AGENTS.md`.
