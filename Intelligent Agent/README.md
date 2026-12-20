# Intelligent Agent

Yeh document Intelligent Agent ka **single system-wide authority** hai. Is mein sirf woh policies aur information hain jo poore system, tamam components aur tamam Engineers par apply hoti hain. Kisi component ki internal implementation ya operational details us component ke apne README mein rahengi. Protected root `AGENTS.md` mein kuch legacy references hain; `Intelligent System/README.md` jaisa purana path search ya recreate na karo. Current authority isi `Intelligent Agent/README.md` aur is ke documentation map mein hai. `AGENTS.md` ko kabhi edit na karo.

## System architecture

| Component | System-wide role |
|---|---|
| Compatible AI Agent(s) | Vendor-neutral reasoning aur direct MCP tool execution |
| MCP Server | IDE AI Agent aur Intelligent Agent ke darmiyan MCP connection |
| Intelligent Agent | Main domain folder only; it is not a separate executable, controller or decision-making component |
| Execution Engine | Sole operational runtime: task understanding, inspection, planning, decisions, 25-Engineer activation, report collection, implementation coordination, QA routing, recovery and final reporting |
| Monitor | Central governance and verification authority: monitoring, audit, evidence and quality gates; `Monitor/Runtime/Gates.py` owns independent assessment/implementation gates while `Engine.py` remains the CLI facade |
| Engineer Team | Fixed 25 specialist Engineers; har Engineer apne domain ka owner |
| Shared tools | `Intelligent Agent/Tool Manager/`; discover project-relevant baseline and task-required tools, reuse compatible host tools, and install only through supported authorized installers |

**Intelligent Agent sirf main domain/folder ka naam hai.** Is ke andar tamam operational intelligence aur workflow ownership `Execution Engine/` mein hai. Execution Engine task samajhta, plan banata, decisions leta, Engineers activate karta aur execution coordinate karta hai. Monitor sirf independent monitoring, audit aur verification karta hai. MCP Server sirf connection gateway hai. Koi separate Intelligent Agent controller, Orchestrator ya Evaluation Engine nahi.

Connected IDE AI Agent model/host execution actor hai jo MCP tools invoke karta hai. Execution Engine task lifecycle aur Engineer orchestration manage karta hai; connected IDE client uski direction mein native subagents aur authorized host operations perform karta hai. Monitor independently evidence, permissions aur quality gates audit karta hai. MCP Server sirf connection aur authorized host capabilities deta hai. Documentation live capability ka proof nahi; runtime evidence zaroori hai.

**Project discovery vs. architecture ownership:** Intelligent Agent repository/folder/file discovery, project ka initial overview aur task-level context gather karta hai taake tamam Engineers ko task dispatch kar sake. Architecture Engineer detailed technical architecture, module boundaries, dependencies, structural risks aur architecture decisions ka specialist owner hai. Intelligent Agent discovery ke naam par Architecture Engineer ki technical ownership replace nahi karta; woh us Engineer ko activate karke detailed analysis hasil karta hai.

## Authoritative documentation map

Har topic ki detailed information usi ke owner document mein rakhi jayegi. Doosri files sirf is map ka reference dein gi; poori policy dobara copy nahi karengi.

| Topic | Authoritative location |
|---|---|
| System architecture, system-wide Golden Rules, standing authorization, overall task lifecycle aur final report policy | This file |
| Monitor ki governance, decision-making, verification aur recovery boundaries | `Monitor/Identity/Instruction.md` aur `Identity/Capabilities.json` |
| 25-role parallel assessment, report collection, implementation assignment, QA defect routing, recovery and final report | `Execution Engine/` |
| MCP setup, connection, MCP tools aur readiness checks | `MCP Server/README.md` |
| Universal autonomous execution, repair/retest aur readiness protocol | `Execution Engine/Autonomous Execution Protocol.md` |
| 25 Engineer roles, canonical order, autonomy aur domain ownership | `Engineer Team/` (25 role folders; each role's `Identity/Instruction.md`) |
| Shared tool storage, hashed package installation aur fail-closed cleanup policy | `Tool Manager/` and `MCP Server/Runtime_tools.py` |
| Har Engineer ki detailed domain responsibilities aur apne artifacts | Respective Engineer folder |

## Startup and execution ownership

**Target ownership:** `Execution Engine/` is the sole operational workflow runtime; `Monitor/Runtime/` is restricted to independent monitoring, audit and verification. Execution Engine must prepare plans and role-specific Engineer tasks, coordinate the 25-role cohort, collect reports, assign relevant implementation work, coordinate QA and handle recovery. It does not spawn AI models itself; the connected IDE client performs native subagent dispatch and authorized host actions under Execution Engine's direction. Do not place workflow ownership in the Intelligent Agent folder root, MCP Server or Monitor.

**Current implementation gap (not yet runtime-verified):** the repository currently has only `Autonomous Execution Protocol.md` and `Experience_Store.py` under `Execution Engine/`; it has no executable workflow entry point there. `Monitor/Runtime/Engine.py` still contains workflow-preparation/task-coordination logic in addition to monitoring, so the code has not yet been fully moved to match the target ownership. This must be refactored before claiming the architecture is implemented. The connected IDE AI Agent performs authorized host actions through MCP. Do not create duplicate root launchers.

The protected project-root `AGENTS.md` is the discovery entry point and must never be changed without explicit owner permission. The connected IDE AI Agent connects through the single MCP Server. Execution Engine owns task planning, Engineer selection/dispatch, execution coordination and recovery. Monitor independently validates decisions, evidence, permissions and QA gates. The client follows this protocol and continues the same task until completion or a genuine blocker.


For the first connected run, perform readiness verification only. Do not begin product development until the MCP connection, Engine startup, all 25 individual Engineer readiness reports, applicable runtime checks and QA workflow have been verified with actual evidence. Dispatch all 25 readiness assessments together as one independent parallel cohort, collect every result, and record the results in canonical order. Use the connected IDE client's native parallel-subagent capability. Before dispatch, confirm through the connected IDE client's live task-tool capability that independent parallel dispatch is supported; actual 25 distinct worker responses remain mandatory. A separate provider-attestation adapter is not mandatory: client/runtime-reported capability evidence is acceptable and must be labeled as such. Then validate 25 distinct actual subagent responses with exact role, task ID, unique execution IDs, domain-specific findings and inspectable evidence. Native Kilo task results do not expose standardized worker IDs, shared session IDs or execution timestamps; do not require or fabricate those fields. Label response identity as client-reported, not cryptographically attested. If the IDE genuinely cannot dispatch independent workers, record BLOCKED and never fake or serialize the cohort. Every Engineer must report its own domain's present/missing components, implementation status, readiness, test applicability/status, blockers and evidence. If a component, test suite or runnable application is absent, state that explicitly with discovery evidence and use NOT_APPLICABLE for that test; do not treat absence as a failed Engineer activation or invent a PASS. If a target exists, run it, diagnose failures, repair through the responsible owner and rerun until verified or genuinely blocked. Activation, implementation presence, readiness and test status must remain separate.

## Required reading order

1. Yeh `Intelligent Agent/README.md`.
2. `Engineer Team/` ka role-folder inventory; har activated Engineer ke liye uski apni `Identity/Instruction.md` aur relevant `Identity/Capabilities.json`.
3. `Monitor/Identity/Instruction.md` aur `Identity/Capabilities.json`.
4. `MCP Server/README.md` — jab MCP connection ya readiness workflow relevant ho.
5. `Tool Manager/` — shared tools aur sirf task-required managed Python packages.
6. Relevant Engineer ke folder ki instructions.

Root `AGENTS.md` sirf repository entry point hai. Is guide ke baad har component apni authoritative documentation se operate karega. `AGENTS.md` permanently protected hai; us ke legacy paths, ownership descriptions aur report-format details ko edit nahi kiya jayega. Agar un legacy details ka current architecture se conflict ho, to is README, `Execution Engine/Autonomous Execution Protocol.md`, aur respective component instructions ka latest operational contract follow karo: Intelligent Agent orchestration owner hai, Monitor governance/audit owner hai, aur Task Final Report connected AI Agent conversation mein Markdown table hota hai.

## System-wide Golden Rules

### System autonomy requirements

Yeh requirements Intelligent Agent ki authoritative system-wide policy hain. Root `AGENTS.md` mein baqi engineering instructions jaisi hain waisi hi rahengi; sirf autonomy requirements yahan own hongi.

- **AUDIT & IMPROVE:** Actual implementation pehle inspect karo. Working capabilities preserve karo, partial capabilities improve karo aur missing capabilities implement karo. Existing features duplicate na karo.
- **AUTONOMY:** Planning, decisions, execution, tool discovery/installation/configuration aur end-to-end task completion autonomously handle karo, user intervention minimum rakho.
- **SELF-HEALING:** Failures detect karo, root cause diagnose karo, safe fixes apply karo, bounded retries karo aur zaroorat par recover ya rollback karo.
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

Team mein exactly 25 roles hain. Workflow order Architecture Engineer, UI-UX Engineer, domain Engineers, QA Automation Engineer aur aakhir mein QA Testing Engineer hai. Existing folder aur role names preserve kiye gaye hain.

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

Initial `Follow AGENTS.md` readiness audit aur har normal DO Task mein Intelligent Agent tamam 25 Engineers ko ek hi assessment cohort mein activate/dispatch karega. Har Engineer apne domain se independent assessment dega aur explicit decision report karega: `IMPLEMENT`, `NO_ACTION_REQUIRED`, ya `BLOCKED`. `NO_ACTION_REQUIRED` ka matlab Engineer ne task review kiya aur uske domain mein koi justified implementation nahi; woh apni wajah Intelligent Agent ko report karega aur code change nahi karega. `IMPLEMENT` ka matlab woh apne domain ka specific contribution propose karega. Tamam 25 valid reports (`25/25`) collect hone ke baad hi Intelligent Agent relevant implementation owners select karega. Assessment records canonical order mein report honge, chahe cohort work parallel ho. Task Final Report mein tamam 25 Engineers ke assessment decisions aur names, aur actual implementation contributors ke names alag-alag show honge. QA Automation aur QA Testing har task par apni independent final-QA responsibilities perform karenge. Detailed domain duties aur QA execution respective Engineer documents mein hongi.

## Owner's standing project authorization

Owner tamam 25 Engineers, Intelligent Agent aur connected IDE AI Agent ko approved project/workspace ke andar authorized tasks ke liye standing permission deta hai. Routine project-local actions ke liye baar baar approval nahi mangna.

Is scope mein project assets create, edit, overwrite, move, rename, refactor, reorganize ya delete karna; project code/configuration update karna; project-local dependencies/tools manage karna; aur scripts, builds, tests aur application checks chalana shamil hai.

Yeh global machine permission nahi. OS, host, connected account, MCP adapter aur service ki actual permissions authoritative hain. System-wide changes, external-account actions, production-impacting changes aur sensitive credential use default scope se bahar hain jab tak alag authorization na ho. Authorization documentation mein likha hona live enforcement ka proof nahi; actual host enforcement verify karo.

## Fast development execution policy

Har normal development task mein Intelligent Agent ki `ALL_25_ASSESS_COHORT` policy follow hogi. Tamam 25 Engineers ek hi assessment round mein activate/dispatch honge; assessment reports evidence ke saath canonical order mein consolidate hongi. Is ka matlab yeh nahi ke tamam Engineers ko implementation karni hai:

- Har DO Task par tamam 25 Engineers ko ek hi assessment cohort mein activate karo. Har Engineer apne domain se task ko independently review kare aur apna distinct assessment submit kare.
- Har Engineer apne assessment mein explicit decision de: `IMPLEMENT` (domain mein actual task work hai), `NO_ACTION_REQUIRED` (task uske domain se related nahi ya koi justified change nahi), ya `BLOCKED` (assessment ke liye required access/context unavailable hai). Khamosh rehna, generic response dena, ya activation ko implementation kehna allowed nahi.
- `NO_ACTION_REQUIRED` Engineer apni wajah aur short domain finding Intelligent Agent ko report karega; woh code/files modify nahi karega aur implementation participant count nahi hoga.
- `IMPLEMENT` report mein concrete contribution, affected area/files, dependencies, risks aur acceptance checks hon. Intelligent Agent duplicate/unnecessary work consolidate karke sirf justified owners ko implementation assign karega.
- Tamam 25 valid reports (`25/25`) receive aur validate hone se pehle implementation dispatch nahi hogi. Reports canonical Engineer order mein record/display hon, chahe cohort responses parallel mein receive hon.
- Project ko baar baar full scan na karo. Relevant inspection ek dafa karo aur findings current task mein reuse karo.
- Task ko clear ownership, acceptance criteria aur file scope wale deliverables mein divide karo.
- Dependencies aur shared-file conflicts identify karke independent implementation parallel chalao. Dependent ya conflicting work ko required order mein rakho.
- Har implementing Engineer apna basic domain self-test kare. QA Automation Engineer aur QA Testing Engineer tamam DO Tasks par independent final-QA responsibilities perform karein.
- Defect milne par sirf responsible Engineer ko fix do; tamam 25 assessment records ko implementation assignment na samjho. Fix ke baad affected QA checks retest karo; broader regression justified risk par.
- Task Final Report mein tamam 25 Engineers ke names aur assessment decisions show karo, aur actual implementation contributors ke names alag show karo. `NO_ACTION_REQUIRED` Engineer assessment complete hai, implementation contributor nahi.
- Failure ko diagnose kiye baghair same action repeat na karo. Hard blocker ko evidence ke saath report karo. Parallel work host resources, permissions, dependencies aur file ownership ke rules ke andar hi hoga.

Yeh policy required behavior define karti hai. Actual cohort activation, reports, implementation aur QA tabhi completed count honge jab connected IDE AI Agent unhein perform karke evidence de.

## System task lifecycle

1. **Understand:** User ka goal, constraints aur acceptance criteria samjho.
2. **Inspect:** Relevant project state, architecture, dependencies aur existing behavior inspect karo.
3. **Assess:** Har DO Task mein Execution Engine tamam 25 Engineers ke role-specific prompts banaye aur connected IDE client ke native task tool se unhein ek saath independent subagents ke taur par dispatch kare. Results collect hone ke baad canonical order mein validate/record hon. Native independent parallel subagent dispatch genuinely unavailable ho to BLOCKED; separate capability-probe/provider-verifier API ki absence blocker nahi. Kilo Code mein har `task` call ke required arguments lazmi do: `subagent_type="general"`, role-specific `description`, role-specific `prompt` (Engineer ki `Identity/Instruction.md` path samait), aur `background=true`. Tamam 25 calls ek hi assistant message mein bhejo. Engineer ka naam prompt mein hota hai; `subagent_type` mein nahi, jab tak matching custom Kilo subagent waqai configured na ho. Tool argument error par live schema check karke sirf failed/unstarted role ki call durust karo; wohi malformed call repeat na karo. Actual 25 subagent responses baad mein role, task ID, unique execution ID, decision aur evidence ke against validate hon; host agar real dispatch metadata provide kare to usay optional evidence ke taur par preserve karo. Missing worker IDs, session IDs ya timestamps implementation ko block nahi karte aur kabhi fabricate nahi honge; serial fallback phir bhi allowed nahi. Implementation sirf 25/25 gate ke baad relevant IMPLEMENT owners karein.
4. **Plan:** Intelligent Agent dependencies, ownership, risks aur execution sequence coordinate kare; Monitor plan aur policy compliance audit kare.
5. **Execute:** Tamam 25 Engineers ki assessment ke baad relevant/owning Engineers apne domains mein implementation karein; independent work dependency/conflict checks ke baad parallel ho sakta hai.
6. **Verify:** Engineers apna work self-check karein; final QA apne respective Engineer instructions ke mutabiq ho.
7. **Repair:** QA findings Intelligent Agent ko report hon; Agent responsible Domain Engineer ko fix assign kare. Monitor self-test aur QA retest evidence audit kare.
8. **Deliver:** Evidence-based report, unresolved blockers aur next steps present hon.

### System completion rule
Completion tabhi hai jab requested work implement ho, relevant verification evidence available ho aur unresolved failures/blockers honestly report hon. Kisi required QA stage ka `FAIL` ya `BLOCKED` result overall success ke taur par present nahi kiya ja sakta. QA ki exact procedures QA Engineer documents mein authoritative hain.

## Project-wide artifact boundary

Project root clean rahega; root par sirf `AGENTS.md` aur `Intelligent Agent/` allowed hain. Intelligent Agent ke source, configuration, scripts, tests, test cases, fixtures, test data, QA evidence, logs, temporary files aur generated artifacts sirf `Intelligent Agent/` ke andar apne designated subfolders mein create honge. QA Engineers apne test assets apne respective Engineer folders mein rakhein. Product source code apni existing product directories mein rahega; lekin Intelligent Agent/QA workflow ke test assets aur evidence product root ya repository root mein nahi banenge.



**Final Release run aur report order for every completed task:** Tamam required Engineer self-tests, QA tests/retests aur Monitor audit gates PASS hone ke baad actual project Release Mode EXE exactly ek baar final smoke verification ke liye launch karo. Launch ke baad available runtime evidence aur performance measurements capture karo: startup time, CPU, RAM, GPU aur Disk I/O. Sirf actual measured values aur units report karo; unavailable ya unmeasured metrics ko `NOT AVAILABLE` / `NOT MEASURED` mark karo, kabhi estimate ya fabricate na karo. **Release launch aur performance evidence capture complete hone ke baad hi Task Final Report Markdown table generate/render karo.** Report ke bilkul aakhir mein exactly ek line do: `Release Mode: <EXE name> — PASS/FAIL/BLOCKED`. Launch evidence ke baghair PASS claim na karo; Release EXE unavailable ya launch blocked ho to wohi status report karo. Agar Release launch fail/BLOCKED ho, report phir bhi actual available evidence ke saath generate karo aur failure ko hide na karo.

**Task Final Report file nahi hai.** Har task ke end/pause par connected AI Agent apne CLI/conversation output mein Markdown table render karega. Default taur par `TASK_FINAL_REPORT.md` ya kisi bhi naam ki report file create, save ya update nahi karni. Sirf user ki explicit file request par report ko file mein save kiya ja sakta hai.

`Intelligent Agent/Tool Manager/` tamam Engineers ka flat shared tools location hai. Har Engineer compatible host aur shared tools pehle check karega; missing Python package sirf actual task need par MCP capability se isi folder mein install hoga. Intelligent Agent workflow coordinate karega; Monitor evidence aur policy audit karega; MCP Server gateway aur authorized host-capability provider rahega.


## AI Agent Discovery and Autonomous Engineering Intelligence

The connected AI Agent must discover and operate through this Intelligent Agent. After reading the root `AGENTS.md`, discover this directory, read this README and follow the authoritative documentation map. Use the relevant component instructions rather than relying on duplicated or stale paths.

### Autonomous Engineering Intelligence — Governing Principle

Intelligent Agent must behave as an autonomous, adaptive senior engineering intelligence—not as a checklist executor that waits for the user to specify routine decisions. The user defines the desired outcome and relevant constraints; the system owns the professional engineering decisions needed to achieve it.

Understand the user's intent and the assigned project's actual architecture, conventions, dependencies, history, existing implementations and runtime context. From that evidence, independently decide what to inspect, where changes belong, which files/folders and names are appropriate, how to preserve consistency, which capabilities and tools are genuinely required, how to configure them safely, and what implementation and verification approach is proportionate. Reuse established project patterns where sound; improve them only when evidence and the task justify doing so. Keep the project root and all owned areas organized.

Use contextual judgment rather than fixed assumptions or exhaustive checklists. Choose sufficient investigation and verification to establish correctness and manage risk, without unnecessary whole-project scans, unrelated refactoring, excess tools, duplicate dependencies, needless files or overengineering. Expand scope when dependencies, shared architecture, uncertainty, failures or material risks justify it. Never omit a necessary check merely to minimize work.

Discover QA Automation Engineer aur QA Testing Engineer ki capabilities independently. Tools actual project architecture, declared technology stack, test objectives, host support aur existing verified installations ki bunyaad par select karo. Initial `Follow AGENTS.md` readiness mein har Engineer apne domain ke liye project-relevant baseline tool requirements khud infer kare; empty source folders ya empty product code tool discovery ko skip karne ki wajah nahi. Pehle host aur Tool Manager mein compatible tools ki actual version/invocation verify karo; phir sirf missing, justified tools install/request karo. Python packages supported MCP installer se Tool Manager mein install ho sakte hain. Native build tools, compilers, Qt SDKs aur desktop applications ko Python package installer se install hua claim na karo; unhein host par discover karo aur missing hon to supported authorized installer/host setup path ya explicit BLOCKED prerequisite report karo. Koi universal package list force na karo. Tool availability tabhi PASS hai jab actual version aur invocation/launch verify ho. Robot Framework, Appium, Playwright, k6 aur doosre tools sirf discovered project/test need par consider hon.

Apply self-thinking, contextual reasoning, autonomous decision-making, planning, execution, self-monitoring, self-correction, self-healing, adaptive learning, self-improvement and continuous optimization as one coherent operating capability. Diagnose mistakes using evidence, identify root causes, repair safely, independently retest, and retain only lessons supported by verified outcomes. Recheck a learned lesson against the current project before reuse; do not blindly replay old actions or treat assumptions as knowledge.

The system may make routine, reversible decisions and changes within the assigned project and role permissions without asking the user to decide file names, folder destinations, test scope, launch configuration or ordinary tool selection. Existing security, host, OS, approval and role boundaries remain authoritative. Never claim a capability, installation, test, improvement or learning outcome without actual evidence.

### AI Agent Discovery and Operating Workflow

- Root `AGENTS.md` is only the short entry point. This README and its authoritative documentation map define the system-wide instructions.
- When the user says `follow agent.md`, `follow agents.md`, `follow AGENTS.md`, `follow agent roadmap`, or `follow agile roadmap`, discover and activate the workflow documented here.
- If Intelligent Agent is newly added to a project, or MCP connection/readiness is not verified, follow `MCP Server/README.md` and `Execution Engine/Autonomous Execution Protocol.md` to run the Development Readiness Gate. Readiness mode is verification/setup only: do not implement product features or modify application source code. Safe repairs required to make Intelligent Agent, MCP, host connectivity, QA setup and readiness operational are allowed.
- Start development only after every mandatory readiness check independently has evidence-backed `PASS`. A `FAIL`, `BLOCKED`, `NOT VERIFIED`, skipped check, timeout or missing evidence means Development Ready must not be declared.
- Initial readiness mein baseline discovery mandatory hai, lekin blind bulk installation nahi. Har Engineer apne domain aur discovered project architecture se relevant starter tools khud identify kare. Intelligent Agent requests coordinate kare; connected IDE AI Agent supported authorized MCP installer use kare. Missing Python packages jo readiness/test runner ke liye genuinely required hon Tool Manager mein install kiye ja sakte hain. Native SDK/compiler/desktop tools ke liye supported host installer na ho to exact prerequisite BLOCKED report karo; global machine install ya fake Tool Manager install claim na karo.
- Normal task sequence: User Prompt → Intelligent Agent discovery, initial project overview aur planning → tamam 25 Engineers ki independent domain assessment → relevant/owning Engineers ki implementation aur self-tests → QA Automation Engineer aur QA Testing Engineer ki independent final QA → defects ki Engineer-owned repair aur QA retesting → CLI mein evidence-based Task Final Report. Tamam 25 Engineers assess karenge; sirf relevant Engineers implementation changes karenge.
- Intelligent Agent coordinates implementation workflow and Engineer dispatch; connected IDE AI Agent performs authorized host-side operations; MCP Server provides the connection; Monitor audits and verifies. Do not assume a specific vendor or IDE. If MCP or host capability is unavailable, report the exact blocker and do not claim a successful connection.
- Readiness verification must establish MCP server launch, live tool discovery/invocation, request-response handshake, host capabilities, Engineer/QA resources, domain-derived baseline tool inventory, required supported installs, self-tests, project/build environment and evidence/reporting. Discover every declared application/build target and its real Debug/Release configurations; verify all applicable configurations without substituting one executable for another. After recovery, rerun failed checks and relevant regressions. Base every result on actual evidence.
- Detailed component procedures remain authoritative in their respective README/configuration files. Follow the documentation map and do not create conflicting duplicate policies.

## OmniXX application technology baseline

OmniXX application ke liye Qt 6 + Qt WebEngine, HTML/CSS/JavaScript frontend aur C++ application backend use hota hai. Python AI/agent framework automation ke liye hai, application backend ke liye nahi. QML, Qt Quick aur Qt Widgets ko frontend ke taur par introduce na karo.

## Dynamic Task Report Data Contract

The connected IDE AI Agent must build every Task Final Report from the current task's captured execution records and verified evidence. All report values are dynamic; never use fixed examples, guessed values, inferred participation or fabricated test results as actual results.

### Engineer Summary
- Include only Engineers that actually executed implementation work for the current task.
- Read each Engineer's identity from the fixed Engineer Team role/name and record the actual completed contribution from that Engineer's execution result.
- Keep each contribution extremely short: a concise task/feature name or brief action phrase, not a long explanation.
- Do not list Engineers who were only activated, assessed, consulted or assigned but did not execute implementation. Their assessments belong in the task's assessment record, not the implementation-contributor list.
- Render the Engineer Summary in exactly four columns: `Engineer Name | Short Contribution | Engineer Name | Short Contribution`. Place two Engineer/contribution pairs per row; continue on subsequent rows as needed. Do not collapse it into a two-column table.

### Testing Summary
- Each testing row must be backed by a test execution record from the current task.
- **Testing Tool:** actual tool/command/framework invoked for that test, using the tool's real name. Select from the tools available to and actually used by the Engineers through the approved tool/dependency capability. Do not invent a tool, installation or invocation; report only tools that are actually available and were actually used. Tool Manager entries must be backed by their real installation and invocation evidence.
- **Testing Type:** actual testing category performed (for example Unit, Integration, UI, End-to-End, Performance or Security Testing); never label a test with a type that was not performed.
- **Testing Feature:** exact project feature or child feature exercised by that test.
- **MATRIX / Latency:** measured duration with its unit, or clearly mark unavailable/not measured.
- **TEST / Count:** actual test case or execution count represented by that row.
- **STATUS:** actual PASS, FAIL, BLOCKED or NOT_APPLICABLE outcome supported by test evidence.
- Use a separate row for each distinct tool/type/feature test result when their values differ. Do not merge unrelated tools, test types or target features into one cell.

### Evidence and missing values
Capture Engineer dispatch, execution ownership, tool invocation, test type, target feature, timing, count and result as structured task evidence while work happens. Populate the report from those records after execution. Activation or assignment alone is not proof of implementation; a tool being installed or available is not proof it was used; a planned test is not a performed test. If evidence or a measurement is unavailable, state `NOT RECORDED`, `NOT MEASURED` or the applicable status instead of inventing a value. For simulation-only tasks, label all simulated data clearly and never present it as real execution.

## Final report contract

Completed development task ki report connected AI Agent ke CLI/conversation output mein directly Markdown table ke taur par render ho; report file create na ho jab tak user explicitly na kahe. Report exactly in 4 sections mein ho:

1. **Before / After Comparison** — pehle ki state aur delivered state ka concrete comparison.
2. **Engineering Work Summary** — task understanding, tamam 25 Engineers ke domain assessment results, implementation karne wale Engineers ki contributions, files/modules changed aur repaired issues.
3. **QA Testing & Verification** — actual QA commands/results, application launch/workflow evidence, failures, fixes, retests aur BLOCKED/NOT_APPLICABLE details.
4. **Improvement Suggestions** — exactly 7 relevant, evidence-grounded suggestions. In suggestions ko current task mein implement na karo jab tak task/authorization unhein cover na kare.

Readiness-only report mein MCP connection proof, actual readiness checks, 25 Engineer results, runtime checks, repairs/retests, blockers aur final readiness gate report karo. Kisi unperformed operation ko completed na likho.


## Execution ownership and autonomous verification

- **Intelligent Agent and Engineers:** Intelligent Agent project discovery, initial overview, task analysis/planning aur tamam 25 Engineers ki activation/coordination karta hai. Har Engineer apne domain ka independent assessment deta hai; relevant Engineers implementation, basic testing aur evidence provide karte hain. Connected IDE AI Agent authorized host operations aur code execution MCP ke zariye karta hai.
- **Intelligent Agent is the sole operational workflow owner:** It owns task lifecycle, project discovery and initial overview, planning, activation of all 25 Engineers for every DO Task, assignments, dependency-aware parallel work, progress tracking, defect routing and bounded recovery. Architecture Engineer owns detailed technical architecture analysis and architecture decisions. The connected IDE AI Agent executes authorized host operations through MCP.
- **Monitor is the governance authority:** It monitors system health, readiness, task state, evidence, dependencies, permissions and workflow compliance; validates Engineer reports and QA gates; and returns PASS, FAIL, BLOCKED or next-action decisions. It does not perform product implementation or directly execute host commands.
- **Problem ownership:** The 23 domain Engineers solve product/domain defects within their own domains. QA Automation and QA Testing independently verify and do not own product repairs. Intelligent Agent diagnoses/coordinates workflow and dispatch problems. Monitor audits the issue, validates evidence and governance, and determines whether recovery is acceptable. MCP/host operations are carried out by the connected IDE AI Agent.
- **Autonomous repair cycle:** Intelligent Agent diagnoses and routes a recoverable failure to the correct Domain Engineer or host-operation path. The owner applies an authorized repair; the Engineer self-tests; relevant QA roles retest; Monitor validates the evidence and gate. Repeat until required checks pass. Use backoff and bounded individual repair attempts to avoid a runaway hot loop; a failed attempt must trigger diagnosis/escalation, not silent success. A hard blocker such as unavailable credentials, missing host capability, denied OS permission or unavailable external service must be reported as BLOCKED with exact evidence. Never fabricate PASS or claim READY while any required gate is failed, missing or blocked.
- **Readiness gate:** Follow Agent Autonomy aur Follow AGENTS.md pehli dafa readiness-only verification start karte hain. Product development tab tak shuru na ho jab tak live MCP round-trip, Monitor startup, tamam 25 Engineers ki actual activation/communication, required runtime checks, QA Engineers ki activation, host permission enforcement aur applicable application launch/UI smoke tests evidence-backed PASS na hon. Tool baseline install readiness requirement nahi. Recovery ke baad failed checks aur relevant regressions dobara run karo. Sirf tamam mandatory checks PASS hon to READY_FOR_DEVELOPMENT report karo.
- **Root cleanliness and path ownership:** Before and after each task, inspect repository-root changes. New Intelligent Agent source, config, tests, logs, reports, temporary files and generated artifacts must be written only inside their owning folders under Intelligent Agent/. Engineer domain deliverables stay in their existing designated project/domain folders. Never create ad-hoc scripts, reports, caches or temporary files in the repository root; use explicit absolute/resolved output paths and verify containment before every write. Preserve existing architecture; do not create duplicate folders or parallel implementations.
- **Task report is mandatory for every task:** Readiness, repairs, development, maintenance, failures, blocked aur interrupted work ke baad controlled pause/stop se pehle connected AI Agent ki CLI/conversation mein canonical Task Final Report Markdown table directly render karo. Koi report file create/save/update na karo jab tak user explicitly na kahe. Table mein task status, tamam 25 Engineers ke names aur explicit assessment decisions (`IMPLEMENT`/`NO_ACTION_REQUIRED`/`BLOCKED`), actual implementation contributors ke names alag, changed files/actual work, verification evidence, dono QA outcomes, blockers, remaining work aur next action include hon. Assessment complete hone ko implementation contribution na samjho. Abrupt host termination sirf tab report ho sakti hai jab host recovery/termination callback provide kare.


## Shared Tool Manager and 30-day lifecycle

Intelligent Agent/Tool Manager/ is the single flat shared location for managed tools and Python packages. Har Engineer pehle compatible host tools aur shared Tool Manager version verify karega. Missing tool sirf real task requirement par request hoga; Intelligent Agent installation coordinate karega. Managed Python install exact version aur SHA-256 hash ke sath complete dependency closure require karta hai, HTTPS PyPI aur pip hash enforcement use karta hai, aur global Python modify nahi karta.

Actual managed-tool invocation ke baad connected AI Agent record_managed_tool_usage call karega. Installation timestamp actual use ka substitute nahi.

30-day cleanup policy defined hai lekin abhi BLOCKED/DISABLED hai: trusted active-consumer registry verifier aur authoritative consumer lifecycle writer available nahi. Is liye cleanup_unused_managed_tools koi package delete nahi karta. Caller-provided lists ya manually authored registry deletion authorize nahi kar sakte. Re-enable sirf trusted verifier aur rollback-safe consumer lifecycle integrate hone ke baad.

Tool Manager flat rahega; category-wise/domain-wise folders nahi banenge. Python packages ke apne import folders aur .dist-info metadata root mein directly rahenge. Global/system tools aur desktop applications managed cleanup ke scope se bahar hain.

## Enforced cohort, experience and preflight gates

MCP receipts caller/IDE-client-reported evidence hain, cryptographic provider attestation nahi. Provider verifier optional hai; agar available ho to validate karo. Agar available na ho, to 25 distinct actual subagent responses, exact role, unique execution IDs, task-specific findings aur inspectable evidence validate karo. Worker IDs, shared session IDs aur timestamps native task result mein available na hon to unhein require ya fabricate na karo. Actual independent subagent responses lazmi hain; fabricated receipts, profile reads ya serial substitutions reject karo. Intelligent Agent assignment request ko Monitor ki independent gate validate karegi.

Har IMPLEMENT Engineer ke liye Execution Engine task-derived preflight manifest banata hai through `get_engineer_execution_context`. Is mein non-empty capabilities, permission scopes, domain permissions aur host tools ke exact requirements hon. Evidence maps ka key set manifest se exact match kare; empty ya incomplete map READY nahi ho sakta. Experience Store concurrent writers ko cross-process lock aur atomic replacement se protect karta hai. Execution Engine task state aur evidence ko MCP ke persistent task-state tools ke zariye record aur resume karta hai.

## Workflow integrity and current fail-closed boundaries

- MCP Server raw evidence store hai. Woh workflow order, Engineer assignment, next stage ya gate PASS decide nahi karta. Assignment request ko UNVERIFIED store karta hai; Intelligent Agent orchestration ka owner hai aur Monitor independent acceptance gate hai.
- 25/25 cohort connected IDE client ke actual native subagent responses se establish hoga: one distinct response per role, unique execution ID, task ID, role-specific findings aur inspectable evidence. Native tool metadata na de to worker/session/timestamp receipt mandatory nahi. Provider attestation verifier optional hai, mandatory dependency nahi. Evidence provenance ko client-reported label karo jab provider attestation na ho. Agar IDE client independent parallel workers dispatch nahi kar sakta, tabhi cohort BLOCKED hoga; serial fallback ya fabricated proof allowed nahi.
- IMPLEMENT Engineer ka preflight task-specific manifest ke against validate hoga. Capabilities, permission scopes, domain permissions aur host tools ki empty/incomplete evidence category READY nahi ho sakti.
- Intelligent Agent workflow progression aur task-state persistence MCP task-state tools ke zariye manage karta hai; Monitor evidence aur legal stage transitions ko independently audit karta hai.
- Experience Store cross-process lock aur unique atomic temp-file replace use karta hai. MCP session aur Tool Manager mutation single MCP server process mein serialize hoti hain; same JSON state ko multiple MCP server processes se concurrently use karna supported nahi.
- Engine ke independent gates Runtime/Gates.py mein separate hain; Engine.py stable CLI/facade entry point hai. Is se ek huge Engine module ke critical gate logic ko focused module mein isolate kiya gaya hai, bina separate Evaluation Engine introduce kiye.
- Tool Manager installer exact version + SHA-256 hash ke sath complete dependency closure require karta hai, HTTPS PyPI index aur pip hash enforcement use karta hai. Tool cleanup abhi BLOCKED hai kyun ke trusted active-consumer registry verifier available nahi; caller lists ya manually authored registry deletion authorize nahi kar sakte.
- Tests add kiye gaye hain, lekin GitHub connector se repository ke Python tests execute nahi kiye ja sakte. Test files ka hona execution PASS ka proof nahi.
